from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},                
    {"id": 7, "title": "Spring Boot", "quantity": -2} 
]

# 1. Khởi tạo FastAPI.
# 2. Khai báo danh sách books.
# 3. Tạo endpoint GET /books/low-stock.
# 4. Tạo danh sách lưu các sách sắp hết hàng.
# 5. Duyệt từng sách trong danh sách books.
# 6. Nếu sách thiếu trường quantity thì bỏ qua.
# 7. Nếu quantity < 0 thì bỏ qua.
# 8. Nếu quantity <= 5 thì thêm vào danh sách kết quả.
# 9. Nếu không có kết quả thì trả về message phù hợp.
# 10. Nếu có kết quả thì trả về danh sách sách sắp hết hàng.

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    for book in books:
        if "quantity" not in book:
            continue
        if book["quantity"] < 0:
            continue
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }