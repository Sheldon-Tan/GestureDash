import cv2
import mediapipe as mp
import numpy as np
import threading
import sys
import os

# ---------- 资源路径辅助（兼容打包和开发） ----------
def resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

# ---------- 重要：设置 MediaPipe 资产目录 ----------
# 如果是打包后运行，将 MEDIAPIPE_ASSETS_DIR 指向临时目录，这样 mediapipe 能找到 modules 文件夹
if getattr(sys, 'frozen', False):
    os.environ['MEDIAPIPE_ASSETS_DIR'] = sys._MEIPASS

# ---------- 手部关键点检测 ----------
mp_hands = mp.solutions.hands

# 不指定 model_asset_path，让 mediapipe 自己去 assets 目录找
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# ---------- 索引与参数 ----------
FINGER_TIPS = [4, 8, 12, 16, 20]
WRIST = 0
THUMB_POINTS = {1, 2, 3, 4}
DIRECTION_RATIO_THRESHOLD = 0.7
RATIO_MARGIN = 0.15
CONVEX_CHECK_POINTS = [5, 6, 7, 9, 10, 11, 13, 14, 15]

# 方向判断阈值
DIRECTION_RATIO_THRESHOLD = 0.7
RATIO_MARGIN = 0.15

# 几何握拳检查点：食指、中指、无名指、小指的中间关节点（排除大拇指所有点）
CONVEX_CHECK_POINTS = [5, 6, 7, 9, 10, 11, 13, 14, 15]

def get_direction_from_landmarks(landmarks):
    """方向判断（排除大拇指的所有点）"""
    wrist_x = landmarks[WRIST].x
    wrist_y = landmarks[WRIST].y
    total = right = left = up = 0

    for i, lm in enumerate(landmarks):
        if i == WRIST or i in THUMB_POINTS:
            continue
        total += 1
        if lm.x > wrist_x:
            right += 1
        if lm.x < wrist_x:
            left += 1
        if lm.y < wrist_y:          # y 向下，所以上方是 y 更小
            up += 1

    if total == 0:
        return None, 0, 0, 0

    r_rat = right / total
    l_rat = left / total
    u_rat = up / total

    ratios = {"forward": r_rat, "backward": l_rat, "jump": u_rat}
    max_dir = max(ratios, key=ratios.get)
    max_val = ratios[max_dir]
    sec_val = sorted(ratios.values(), reverse=True)[1]

    if max_val > DIRECTION_RATIO_THRESHOLD and (max_val - sec_val) > RATIO_MARGIN:
        return max_dir, r_rat, l_rat, u_rat
    return None, r_rat, l_rat, u_rat

def is_geometric_fist(landmarks):
    """
    几何握拳判断：
    1. 用 0 (手腕) 和五指指尖 4,8,12,16,20 构建凸包。
    2. 检查 5,6,7,9,10,11,13,14,15 中是否有任一点不在凸包内。
    3. 如果有任一点在外面 → 认为是握拳 (手指弯曲)，返回 True。
    """
    hull_pts = [0, 4, 8, 12, 16, 20]
    pts = np.array([(landmarks[i].x, landmarks[i].y) for i in hull_pts], dtype=np.float32)
    hull = cv2.convexHull(pts)
    if hull is None or len(hull) < 3:
        return False

    for i in CONVEX_CHECK_POINTS:
        pt = (landmarks[i].x, landmarks[i].y)
        if cv2.pointPolygonTest(hull, pt, False) < 0:   # 点在外部
            return True
    return False

def draw_landmarks(frame, hand_landmarks):
    """绘制关键点和骨架连线"""
    h, w, _ = frame.shape
    for idx, lm in enumerate(hand_landmarks.landmark):
        cx, cy = int(lm.x * w), int(lm.y * h)
        if idx == WRIST:
            color = (255, 0, 0)          # 手腕蓝色
        elif idx in FINGER_TIPS:
            color = (0, 0, 255)          # 指尖红色
        else:
            color = (0, 255, 0)          # 其他绿色
        cv2.circle(frame, (cx, cy), 5, color, -1)

    for conn in mp_hands.HAND_CONNECTIONS:
        p1 = hand_landmarks.landmark[conn[0]]
        p2 = hand_landmarks.landmark[conn[1]]
        x1, y1 = int(p1.x * w), int(p1.y * h)
        x2, y2 = int(p2.x * w), int(p2.y * h)
        cv2.line(frame, (x1, y1), (x2, y2), (255, 255, 255), 2)

def camera_loop(cmd_dict, lock):
    """摄像头主循环：手势识别 + 命令更新"""
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("摄像头打开失败")
        return
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
    cv2.namedWindow("Gesture Camera", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Gesture Camera", 320, 240)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # 镜像显示，并转换为RGB用于MediaPipe
        display_frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        new_cmd = cmd_dict["cmd"]   # 默认保持上一命令
        fist_detected = False
        dir_name = None

        if results.multi_hand_landmarks:
            # 只取第一只手
            hand_lms = results.multi_hand_landmarks[0]
            draw_landmarks(display_frame, hand_lms)

            # 握拳检测（几何凸包）
            if is_geometric_fist(hand_lms.landmark):
                new_cmd = "stop"
                fist_detected = True
            else:
                # 方向判断
                direction, _, _, _ = get_direction_from_landmarks(hand_lms.landmark)
                dir_name = direction
                if direction:
                    new_cmd = direction
        else:
            # 没有检测到手 → 停止
            new_cmd = "stop"

        # 更新共享命令
        with lock:
            cmd_dict["cmd"] = new_cmd

        # 画面调试信息
        cv2.putText(display_frame, f"Command: {new_cmd}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        if fist_detected:
            cv2.putText(display_frame, "FIST (geometry)", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        elif dir_name:
            cv2.putText(display_frame, f"Dir: {dir_name}", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            if not results.multi_hand_landmarks:
                cv2.putText(display_frame, "No Hand", (10, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        cv2.imshow("Gesture Camera", display_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def start_gesture_thread():
    """启动手势识别线程，返回命令字典和锁"""
    cmd_dict = {"cmd": "stop"}
    lock = threading.Lock()
    t = threading.Thread(target=camera_loop, args=(cmd_dict, lock), daemon=True)
    t.start()
    return cmd_dict, lock