"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""


def top_k_v1(sales, k):
    """Giải pháp thứ nhất của bạn. Trả về list k bộ (mã, số lượng bán) bán chạy nhất (xem đề, mục 2.1)."""
    if k <= 0 or not sales:
        return []
    sorted_sales = sorted(sales, key=lambda item: item["sold"], reverse=True)
    result=[]
    for item in sorted_sales[:k]:
        result.append((item["code"], item["sold"]))
    return result


def top_k_v2(sales, k):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    if k <= 0 or not sales:
        return []
    top = []
    for item in sales:
        product = (item["code"], item["sold"])
        position = 0
        while position < len(top) and top[position][1] >= product[1]:
            position += 1
        if position < k:
            top.insert(position, product)
            if len(top) > k:
                top.pop()

    return top


def top_message(sales, k):
    """Trả về thông báo bảng xếp hạng, dùng giải pháp bạn chọn (xem đề, mục 2.2)."""
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."
    
    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."
    
    top = top_k_v2(sales, k)
    
    actual_k = len(top)
    message = []

    for code, sold in top:
        message.append(f"{code} ({sold})")

    return f"Top {actual_k} bán chạy: " + ", ".join(message)


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])
