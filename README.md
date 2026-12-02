# Тепло и вкус

Сайт ресторана на Django с регистрацией, личным кабинетом, бонусной системой,
выбором столика в зале, отзывами и мероприятиями.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте `http://127.0.0.1:8000/`.

Управление контентом и бронированиями доступно через
`http://127.0.0.1:8000/admin/`.
