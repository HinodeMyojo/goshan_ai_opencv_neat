import cv2
import numpy as np
import mss

monitor = {"top": 300, "left": 400, "width": 1100, "height": 500}

with mss.mss() as sct:
    while True:
        img = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        # Переводим в HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Диапазон для коричневого (подбирается вручную!)
        lower_brown = np.array([5, 100, 100])   # H, S, V
        upper_brown = np.array([20, 255, 255])

        # Маска
        mask = cv2.inRange(hsv, lower_brown, upper_brown)

        # Находим контуры на маске
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            if w > 30 and h > 60:  # фильтр по размеру
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Показываем результат
        cv2.imshow("Frame", frame)
        cv2.imshow("Mask", mask)

        if cv2.waitKey(25) & 0xFF == 27:
            cv2.destroyAllWindows()
            break
