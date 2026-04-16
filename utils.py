from datetime import datetime, timedelta

PENALTY_PER_DAY = 5000  # phạt 5,000 mỗi ngày quá hạn
DEFAULT_BORROW_DAYS = 5

def compute_due_date(start=None):
    start = start or datetime.utcnow()
    # TẠM THỜI TRỪ ĐI 2 NGÀY ĐỂ TEST
    #return start - timedelta(days=2)
    
    #hàm đúng
    return start + timedelta(days=DEFAULT_BORROW_DAYS)
def compute_penalty(due_at, returned_at=None, now=None):
    now = returned_at or now
    now = now or datetime.utcnow()
    if now <= due_at:
        return 0
    days = (now.date() - due_at.date()).days
    return days * PENALTY_PER_DAY
