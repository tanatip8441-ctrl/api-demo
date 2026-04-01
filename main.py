# สร้าง หน้าโปรแกรม ที่ต้อนรับ และให้พิมชื่อลงไปรับค่า แล้วจะออกมาเป็น "สวัดดี พร้อมชื่อ"
#  สวัดดี ยินดีต้อนรับเขาสู่ เว็บ
# ให้พิ่มลงชื่อ (......)
# แล้วกดปุ้ม [] แล้วจะขึ้นว่า
# ยินดีที่รู้จัก ......
from fastapi import FastAPI
app = FastAPI()
list_name = set()
@app.get("/")
async def massage():
    return {"message":"สวัดดี ยินดีต้อนรับเขาสู่ เว็บ"}
@app.post("/hi-users")
async def get_users(users:str):
    if users in list_name :
        return {"know": "เราได้ทำความรู้จักกับคุณแล้ว"}
    elif users not in list_name:
        list_name.add(users)
        return {"hello": f"ยินดีที่รู้จัก{users}"}
    else:
        return {"result": "error"}
