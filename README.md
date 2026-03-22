# 🍜 ครัวริมทาง — Food Shop Web App

เว็บแอปขายอาหารสร้างด้วย Flask โครงสร้างเดียวกับ pokemon-go แต่เปลี่ยน domain เป็นร้านอาหาร

## โครงสร้างโปรเจกต์

```
food-shop/
├── main.py
├── requirements.txt
└── food_app/
    ├── __init__.py          # create_app() + blueprints
    ├── extensions.py        # db, login_manager, bcrypt
    ├── models.py            # User, Category, Food
    ├── data.py              # seed food categories
    ├── templates/
    │   └── layout.html      # base template
    ├── core/                # หน้าแรก + รายละเอียดอาหาร
    │   ├── routes.py
    │   └── templates/core/
    │       ├── index.html
    │       └── food_detail.html
    ├── users/               # auth: register/login/profile
    │   ├── routes.py
    │   └── templates/users/
    │       ├── login.html
    │       ├── register.html
    │       ├── profile.html
    │       ├── change_password.html
    │       └── index.html
    └── menu/                # จัดการเมนูอาหาร (CRUD)
        ├── routes.py
        └── templates/menu/
            ├── index.html
            ├── new_food.html
            └── edit_food.html
```

## ฟีเจอร์

- 🏠 **หน้าแรก** — แสดงเมนูอาหารทั้งหมด, ค้นหา, กรองหมวดหมู่, pagination
- 🍽️ **รายละเอียดอาหาร** — ดูข้อมูลเมนู ราคา คำอธิบาย สถานะ
- 👤 **ระบบ auth** — สมัครสมาชิก, เข้าสู่ระบบ, โปรไฟล์, เปลี่ยนรหัสผ่าน
- 📋 **จัดการเมนู** — เพิ่ม / แก้ไข / ลบ เมนูของตัวเอง (ต้อง login)
- 🏷️ **หมวดหมู่** — 12 หมวดหมู่อาหาร, many-to-many กับเมนู

## การติดตั้ง

```bash
pip install -r requirements.txt

# ตั้งค่า environment variables
export DATABASE_URL="postgresql://user:pass@localhost/foodshop"
export SECRET_KEY="your-secret-key"

# รัน
flask --app main run --debug
```

## Models

| Model    | ฟิลด์หลัก                                        |
|----------|--------------------------------------------------|
| User     | username, email, password, firstname, lastname   |
| Food     | name, price, description, img_url, is_available  |
| Category | name                                             |

Food ↔ Category เชื่อมแบบ many-to-many ผ่านตาราง `food_category`
