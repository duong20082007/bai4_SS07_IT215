from fastapi import FastAPI, HTTPException

app = FastAPI()

orders_dict = {
    1: {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

@app.get('/orders/{order_id}/payment')
def get_payment_info(order_id: int):
    try:
        if order_id not in orders_dict:
            raise HTTPException(
                status_code=404, 
                detail="Đơn hàng không tồn tại"
            )

        target_order = orders_dict[order_id]
        
        payment_data = {
            'payment_status': target_order['payment_status'],
            'method': target_order['method']
        }

        return {
            'message': 'Lấy lịch sử thanh toán thành công',
            'data': payment_data
        }

    except HTTPException:
        raise HTTPException
        
    except Exception:
        raise HTTPException(
            status_code=500, 
            detail="Hệ thống đang gặp sự cố, vui lòng thử lại sau"
        )