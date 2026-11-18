# Practical Machine Learning and Deep Learning

Среда подготовлена с Python 3.11. Для повторного создания среды:

```bash
python3.11 -m venv Practical-Machine-Learning-and-Deep-Learning
source Practical-Machine-Learning-and-Deep-Learning/bin/activate
pip install -r requirements-lock.txt
jupyter lab
```

Запуск ноутбука с сохранением результата в исходный файл:

```bash
Practical-Machine-Learning-and-Deep-Learning/bin/python run_lab.py lab05
```

Для lab01 необходим датасет соревнования CelebA с `train.csv`, `test.csv` и папкой `img_align_celeba`. Поместите их в `lab01/data` или укажите путь к каталогу в переменной окружения `CELEBA_DATA_DIR`. Ноутбук сохраняет модель и `submission.csv` в рабочем каталоге.

Lab02 использует ClearML и требует личные ключи; не публикуйте их в ноутбуке. Lab08, lab10, lab11 и lab12 загружают данные и модели из внешних источников. Некоторые примеры требуют GPU и больших вычислительных ресурсов; в lab12 также присутствует публикация модели в Hugging Face. Lab03 отсутствует в исходном наборе файлов.

Каждая лабораторная находится в своей папке `labXX/`; соответствующие данные можно положить в `labXX/data/`. Открывайте ноутбук из его папки, чтобы относительные пути к данным и результатам работали корректно.

Данные и кэши Hugging Face/Kaggle для lab08, lab10 и lab12 размещаются в папке `data` соответствующей лабораторной. Ноутбуки настроены использовать эти кэши. Для lab08 дополнительно сохранены COCO8, изображение примера, веса YOLO и ResNet-34; CIFAR-100 проверен по контрольной сумме и распакован.

Для запуска отдельной лабораторной из корня проекта: `Practical-Machine-Learning-and-Deep-Learning/bin/python run_lab.py lab08`. Скрипт сохраняет выполненный ноутбук на месте исходного, а при ошибке записывает в него частичные результаты. Журналы текущих пакетных запусков находятся в `logs/`.
