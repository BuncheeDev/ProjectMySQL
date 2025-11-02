# การติดตั้งและใช้งาน Student Management System

## ขั้นตอนการติดตั้ง

### 1. ติดตั้ง Dependencies
```bash
pip install -r requirements.txt
```

### 2. ติดตั้งและเปิด MySQL Server
- ตรวจสอบว่า MySQL Server ทำงานอยู่บน port 3306
- ตั้งค่า root user (ใช้ password ว่างสำหรับ local development)

### 3. สร้าง Database และ Import ข้อมูล
เปิด MySQL Command Line หรือ MySQL Workbench แล้วรันคำสั่ง:

```bash
# วิธีที่ 1: ใช้ MySQL Command Line
mysql -u root -p < database.sql

# วิธีที่ 2: ใช้ MySQL Command Line โดยตรง
mysql -u root
```

จากนั้นรันคำสั่ง SQL ใน `database.sql` ไฟล์

หรือคัดลอกเนื้อหาจากไฟล์ `database.sql` และรันใน MySQL Workbench

### 4. ตรวจสอบการเชื่อมต่อ Database
แก้ไขไฟล์ `config.py` หากจำเป็น:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # เปลี่ยนถ้าคุณมี password
    'port': 3306,
    'database': 'student_db'
}
```

### 5. รันแอปพลิเคชัน
```bash
python app.py
```

หรือ

```bash
flask run
```

แอปพลิเคชันจะทำงานที่: `http://localhost:5000`

## การใช้งาน

### หน้าเว็บ (Web Interface)

1. **หน้าแสดงรายชื่อนักศึกษา**: `http://localhost:5000/students`
   - แสดงรายชื่อนักศึกษาทั้งหมด 200 คน
   - สามารถดู, แก้ไข, และลบข้อมูลได้

2. **เพิ่มนักศึกษา**: `http://localhost:5000/student/add`
   - กรอกข้อมูลนักศึกษาใหม่

3. **ดูข้อมูลนักศึกษา**: `http://localhost:5000/student/<id>`
   - แสดงข้อมูลนักศึกษารายบุคคล

4. **แก้ไขข้อมูล**: `http://localhost:5000/student/edit/<id>`
   - แก้ไขข้อมูลนักศึกษา

### API Endpoints

1. **ดูข้อมูลนักศึกษาทั้งหมด (JSON)**:
   ```
   GET http://localhost:5000/api/students
   ```

2. **ดูข้อมูลนักศึกษารายบุคคล (JSON)**:
   ```
   GET http://localhost:5000/api/student/<id>
   ```

## โครงสร้างโปรเจกต์

```
ProjectMySQL/
├── app.py                 # Flask application หลัก
├── config.py              # การตั้งค่า database
├── database.sql           # SQL script สำหรับสร้าง database และข้อมูล 200 records
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html         # Template หลัก
│   ├── students.html     # หน้าแสดงรายชื่อนักศึกษา
│   ├── student_detail.html  # หน้าแสดงข้อมูลนักศึกษา
│   ├── student_form.html # ฟอร์มเพิ่ม/แก้ไขนักศึกษา
│   └── error.html        # หน้า error
├── SETUP.md              # คู่มือติดตั้งนี้
└── README.md             # รายละเอียดโปรเจกต์

```

## ฟีเจอร์

✅ **CRUD Operations**:
- Create: เพิ่มนักศึกษาใหม่
- Read: แสดงรายชื่อและดูข้อมูลนักศึกษา
- Update: แก้ไขข้อมูลนักศึกษา
- Delete: ลบข้อมูลนักศึกษา

✅ **List Data**: แสดงรายชื่อนักศึกษาทั้งหมด 200 records

✅ **REST API**: API endpoints สำหรับดึงข้อมูล JSON

✅ **Responsive UI**: หน้าเว็บที่สวยงามและใช้งานง่าย

## การแก้ปัญหา

### ปัญหา: ไม่สามารถเชื่อมต่อ Database
- ตรวจสอบว่า MySQL Server ทำงานอยู่
- ตรวจสอบ username, password, และ port ใน `config.py`
- ตรวจสอบว่าได้สร้าง database `student_db` แล้ว

### ปัญหา: Import Error
- ตรวจสอบว่าได้ติดตั้ง dependencies ครบถ้วน: `pip install -r requirements.txt`

### ปัญหา: Flask ไม่ทำงาน
- ตรวจสอบว่า Python version 3.x ขึ้นไป
- ลองรัน: `python -m flask run`

## หมายเหตุ

- โปรเจกต์นี้ใช้สำหรับการพัฒนาแบบ local เท่านั้น (development mode)
- ควรเปลี่ยน `app.secret_key` ก่อนนำไป production
- ควรใช้ environment variables สำหรับ database credentials ใน production
