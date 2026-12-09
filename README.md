# movie_ticket_py7
website for selling movie tickets using FastAPI with my students

## Ishga tushirish

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

## Endpointlar (`/api/Tickets`)

| Metod | Yo'l | Vazifasi |
|---|---|---|
| POST | `/` | bilet sotish (oddiy 40 000, VIP 80 000 so'm; band joy → 409) |
| GET | `/` | barcha biletlar |
| GET / PUT / DELETE | `/{ticket_id}` | bitta bilet: ko'rish, o'zgartirish, bekor qilish |
| GET | `/movies/{movie_name}` | film bo'yicha biletlar |
| GET | `/movies/{movie_name}/free-seats` | bo'sh joylar (1–50) |
