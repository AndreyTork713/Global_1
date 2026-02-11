import cv2


def show_camera(camera_index=0, mirror=True, width=640, height=480):
    """
    Функция для отображения видео с камеры

    Параметры:
    camera_index: индекс камеры (обычно 0 - встроенная)
    mirror: отражать ли изображение по горизонтали (для фронтальной камеры)
    width: ширина окна
    height: высота окна
    """

    cap = cv2.VideoCapture(camera_index)

    # Устанавливаем разрешение
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    if not cap.isOpened():
        print(f"Ошибка: не удалось открыть камеру с индексом {camera_index}")
        return

    print("=== Управление ===")
    print("q - выход")
    print("s - сохранить текущий кадр")
    print("f - переключить во весь экран")
    print("c - изменить камеру (если доступно несколько)")

    frame_count = 0
    fullscreen = False

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                print("Ошибка чтения кадра")
                break

            # Если нужно зеркальное отображение (для фронтальной камеры)
            if mirror:
                frame = cv2.flip(frame, 1)

            # Добавляем информацию о кадре
            frame_info = f"Кадр: {frame_count} | Разрешение: {frame.shape[1]}x{frame.shape[0]}"
            cv2.putText(frame, frame_info, (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # Отображаем кадр
            cv2.imshow('Фронтальная камера', frame)

            # Обработка клавиш
            key = cv2.waitKey(1) & 0xFF

            if key == ord('q'):  # Выход
                break
            elif key == ord('s'):  # Сохранить кадр
                filename = f"frame_{frame_count}.jpg"
                cv2.imwrite(filename, frame)
                print(f"Кадр сохранен как {filename}")
            elif key == ord('f'):  # Переключить полный экран
                fullscreen = not fullscreen
                if fullscreen:
                    cv2.setWindowProperty('Фронтальная камера', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
                else:
                    cv2.setWindowProperty('Фронтальная камера', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_NORMAL)

            frame_count += 1

    except Exception as e:
        print(f"Произошла ошибка: {e}")

    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("Программа завершена")


if __name__ == "__main__":
    # Для проверки доступных камер можно использовать этот код:
    # for i in range(5):
    #     cap = cv2.VideoCapture(i)
    #     if cap.isOpened():
    #         print(f"Камера {i} доступна")
    #         cap.release()

    show_camera(camera_index=0, mirror=True, width=1280, height=720)