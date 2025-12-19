# FastAPI Todo App

Todo App ขนาดเล็กที่สร้างด้วย FastAPI และ Tailwind CSS
มีการสร้าง models 2 ส่วนคือส่วนของ task เเละ ข้อมูล user  

ส่วนของ api ที่สร้าง เเละการจัดการ api เพื่อเทสทั้ง2ส่วน 200
![alt text](api_docs.png)
![alt text](api_redoc.png)

หน้า page สำหรับการ login
![alt text](login.png)

หน้าสำหรับการจัดการ todo สามารภ เพิ่ม ลบ อัปเดตrask เเละปรับเปลี่ยนสถานะของ task ตามงานที่เราทำได้
![alt text](todo.png)
เมื่อกดเเก้ไขข้อมูลหรือเเก้ไข task จะเเดสกงเป็น dialog เพื่อให้เเก้รายละเอียด วันที่เเละสถานะ
![alt text](edit_todo.png)
ขั้นการเปิด หน้า page เข้า path \ข้อสอบ นวก.คอมฯ PDPA\buhanurdin_s\todo_app>python -m uvicorn main:app --reload เเละใช้สำคั่งข้างต้น จะเเสดงหน้า login เพื่อเข้าไปยัง หน้า todo http://127.0.0.1:8000/login 
login โดยใช้
"admin": password"1234"
"user1": password"abcd"


เเล้วจึงจะสามารถเข้าหน้าของ todo เพื่อจัดการกับ task todo ของตัวเองได้ 
http://127.0.0.1:8000/todo?user=admin
สามารถทำการ filetr task เพื่อจัดการกรณีข้อมูล task เยอะเกินไป