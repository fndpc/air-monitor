## 6. Архитектура приложения

Планируемая структура проекта:

```text
air_monitor/
├── boot.py
├── main.py
├── config.py
├── hardware/
│   ├── display.py
│   ├── buttons.py
│   ├── scd40.py
│   └── battery.py
├── ui/
│   ├── dashboard.py
│   ├── screens.py
│   ├── widgets.py
│   ├── colors.py
│   └── fonts.py
└── services/
    ├── sensor_service.py
    ├── history.py
    └── settings.py
```

Назначение разделов:

- `hardware/` — взаимодействие с дисплеем, кнопками, датчиком и аккумулятором.
- `ui/` — отрисовка экранов и графических элементов.
- `services/` — обработка показаний, история и настройки.
- `config.py` — общие параметры устройства.
- `main.py` — запуск и основной цикл приложения.

Это целевая структура приложения, а не фактическая структура установленной прошивки.
