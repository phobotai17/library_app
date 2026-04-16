import os
from datetime import datetime, timedelta
from app import create_app
from extensions import db, mail
from models import BorrowRecord, BorrowStatus, User
from flask_mail import Message

def send_due_date_reminders():
    print("Bắt đầu tác vụ gửi email nhắc nhở...")
    
    # Tính toán ngày cần nhắc
    # Chúng ta muốn nhắc những ai có hạn trả VÀO 3 NGÀY TỚI
    reminder_date = (datetime.utcnow() + timedelta(days=5)).date()

    # Tìm tất cả các phiếu mượn sắp hết hạn và CHƯA TRẢ
    records_to_remind = BorrowRecord.query.filter(
        db.func.date(BorrowRecord.due_at) == reminder_date,
        BorrowRecord.status == BorrowStatus.BORROWED
    ).all()

    if not records_to_remind:
        print("Không tìm thấy phiếu mượn nào sắp hết hạn hôm nay.")
        return

    print(f"Tìm thấy {len(records_to_remind)} phiếu mượn cần nhắc nhở.")

    for record in records_to_remind:
        try:
            user = record.user
            book = record.book
            
            if not user.email:
                print(f"User ID {user.id} không có email. Bỏ qua.")
                continue

            print(f"Đang gửi email cho {user.email} về sách '{book.title}'...")
            
            msg = Message(
                subject=f"[Thư viện] Nhắc nhở trả sách: {book.title}",
                recipients=[user.email],
                body=f"""
Chào {user.name},

Hệ thống thư viện xin thông báo, cuốn sách "{book.title}" 
bạn đang mượn sẽ hết hạn vào ngày {record.due_at.strftime('%d-%m-%Y')}.

Vui lòng sắp xếp trả sách đúng hạn.

Trân trọng,
Hệ thống Thư viện.
                """
            )
            mail.send(msg)
            print(f"Đã gửi email thành công cho {user.email}.")

        except Exception as e:
            print(f"LỖI khi gửi email cho {user.email}: {str(e)}")

    print("Hoàn tất tác vụ gửi email.")

# --- Phần để chạy script ---
if __name__ == "__main__":
    # Tải ứng dụng Flask để script này có thể
    # truy cập vào CSDL (db), mail, và models
    app = create_app()
    
    # Chạy hàm trong "application context" của Flask
    with app.app_context():
        send_due_date_reminders()