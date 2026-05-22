import random

MOCK_RESULTS = {
    # --- reservation ---
    "check_availability": lambda args: {
        "available": True,
        "options": [
            {
                "table_id": "T12",
                "type": "exact_match",
                "capacity": args.get("party_size", 2),
            },
            {
                "table_id": "T8",
                "type": "upgrade",
                "capacity": args.get("party_size", 2) + 2,
            },
        ],
    },
    "create_reservation": lambda args: {
        "reservation_id": f"#RES-{random.randint(10000, 99999)}",
        "status": "confirmed",
        "date": args.get("date", ""),
        "time": args.get("time", ""),
        "party_size": args.get("party_size", 2),
        "name": args.get("name", ""),
    },
    "get_reservation": lambda args: {
        "reservation_id": args.get("reservation_id", "#RES-00000"),
        "status": "confirmed",
        "date": "2026-05-22",
        "time": "19:00",
        "party_size": 4,
        "name": "张三",
        "phone": "13800138000",
    },
    "get_reservations_by_phone": lambda args: {
        "reservations": [
            {
                "reservation_id": "#RES-12345",
                "date": "2026-05-22",
                "time": "19:00",
                "party_size": 4,
                "status": "confirmed",
            },
            {
                "reservation_id": "#RES-12346",
                "date": "2026-05-25",
                "time": "18:30",
                "party_size": 2,
                "status": "confirmed",
            },
        ]
    },
    "cancel_reservation": lambda args: {
        "reservation_id": args.get("reservation_id", ""),
        "status": "cancelled",
        "refund": "full" if random.random() > 0.3 else "partial",
        "message": "已成功取消预定",
    },
    "modify_reservation": lambda args: {
        "reservation_id": args.get("reservation_id", ""),
        "updated_fields": args.get("changes", {}),
        "status": "modified",
        "message": "预定已修改",
    },
    "mark_arrival": lambda args: {
        "reservation_id": args.get("reservation_id", ""),
        "status": "arrived",
        "actual_party_size": args.get("actual_party_size", 0),
        "table_assigned": "T12",
        "message": "已标记到店",
    },
    # --- payment ---
    "create_payment": lambda args: {
        "payment_id": f"#PAY-{random.randint(10000, 99999)}",
        "order_id": args.get("order_id", ""),
        "method": args.get("method", "credit_card"),
        "amount": f"${random.randint(20, 200)}.00",
        "status": "pending",
    },
    "check_payment_status": lambda args: {
        "payment_id": args.get("payment_id", args.get("order_id", "")),
        "status": random.choice(["completed", "pending", "processing"]),
        "amount": "$85.00",
        "method": "credit_card",
    },
    "refund": lambda args: {
        "refund_id": f"#REF-{random.randint(10000, 99999)}",
        "order_id": args.get("order_id", ""),
        "amount": args.get("amount", 0),
        "status": "processing",
        "message": "退款已发起，预计3-5个工作日到账",
    },
    "add_tip": lambda args: {
        "order_id": args.get("order_id", ""),
        "tip_type": args.get("tip_type", ""),
        "value": args.get("value", 0),
        "new_total": "$95.00",
        "message": "小费已添加",
    },
    # --- menu ---
    "get_menu": lambda args: {
        "date": args.get("date", ""),
        "items": [
            {
                "item_id": "ITEM_001",
                "name": "宫保鸡丁",
                "price": 38.0,
                "category": "主菜",
            },
            {
                "item_id": "ITEM_002",
                "name": "麻婆豆腐",
                "price": 28.0,
                "category": "主菜",
            },
            {
                "item_id": "ITEM_003",
                "name": "蛋花汤",
                "price": 12.0,
                "category": "汤品",
            },
            {"item_id": "ITEM_004", "name": "白米饭", "price": 3.0, "category": "主食"},
        ],
    },
    "get_item_detail": lambda args: {
        "item_id": args.get("item_id", ""),
        "name": "宫保鸡丁",
        "price": 38.0,
        "description": "经典川菜，鸡肉丁配花生、干辣椒炒制",
        "modifiers": [
            {
                "group_id": "spice",
                "label": "辣度",
                "required": True,
                "max_choices": 1,
                "options": [
                    {"id": "mild", "label": "微辣"},
                    {"id": "medium", "label": "中辣"},
                    {"id": "hot", "label": "特辣"},
                ],
            },
            {
                "group_id": "size",
                "label": "份量",
                "required": True,
                "max_choices": 1,
                "options": [
                    {"id": "regular", "label": "标准", "price": 0},
                    {"id": "large", "label": "大份", "price": 10},
                ],
            },
        ],
        "allergens": ["peanut"],
    },
    "validate_modifiers": lambda args: {
        "valid": True,
        "errors": [],
        "warnings": [],
    },
    "calculate_price": lambda args: {
        "item_id": args.get("item_id", ""),
        "base_price": 38.0,
        "modifier_surcharge": 10.0,
        "total": 48.0,
    },
    "get_daily_specials": lambda args: {
        "date": args.get("date", ""),
        "specials": [
            {
                "item_id": "ITEM_101",
                "name": "今日特价-水煮鱼",
                "original_price": 68.0,
                "special_price": 48.0,
            },
            {
                "item_id": "ITEM_102",
                "name": "今日特价-糖醋里脊",
                "original_price": 45.0,
                "special_price": 32.0,
            },
        ],
    },
    "recommend_by_taste": lambda args: {
        "recommendations": [
            {
                "item_id": "ITEM_005",
                "name": "水煮牛肉",
                "price": 58.0,
                "score": 0.95,
                "reason": "符合 spicy 口味偏好",
            },
            {
                "item_id": "ITEM_001",
                "name": "宫保鸡丁",
                "price": 38.0,
                "score": 0.88,
                "reason": "经典辣味菜品",
            },
        ],
    },
    "get_menu_by_category": lambda args: {
        "category_id": args.get("category_id", ""),
        "items": [
            {"item_id": "ITEM_001", "name": "宫保鸡丁", "price": 38.0},
            {"item_id": "ITEM_002", "name": "麻婆豆腐", "price": 28.0},
        ],
    },
    "search_menu": lambda args: {
        "query": args.get("query", ""),
        "results": [
            {
                "item_id": "ITEM_001",
                "name": "宫保鸡丁",
                "price": 38.0,
                "relevance": 0.95,
            },
            {
                "item_id": "ITEM_005",
                "name": "水煮牛肉",
                "price": 58.0,
                "relevance": 0.72,
            },
        ],
    },
    # --- ordering ---
    "add_to_cart": lambda args: {
        "cart_id": f"#CART-{random.randint(1000, 9999)}",
        "item_id": args.get("item_id", ""),
        "quantity": args.get("quantity", 1),
        "message": "已加入购物车",
    },
    "place_order": lambda args: {
        "order_id": f"#ORD-{random.randint(10000, 99999)}",
        "status": "confirmed",
        "note": args.get("note", ""),
        "reservation_id": args.get("reservation_id", ""),
        "estimated_time": "25分钟",
    },
    "modify_order": lambda args: {
        "order_id": args.get("order_id", ""),
        "changes": args.get("changes", {}),
        "status": "modified",
        "message": "订单已更新",
    },
    "set_fulfillment_method": lambda args: {
        "method": args.get("method", "dine_in"),
        "status": "updated",
        "message": f"取餐方式已设置为: {args.get('method', 'dine_in')}",
    },
    "validate_delivery_address": lambda args: {
        "valid": True,
        "in_service_area": True,
        "estimated_delivery_fee": "$5.00",
    },
    "reorder": lambda args: {
        "original_order_id": args.get("order_id", ""),
        "cart_id": f"#CART-{random.randint(1000, 9999)}",
        "items_copied": 3,
        "message": "已将原订单内容复制到购物车",
    },
    "estimate_wait_time": lambda args: {
        "fulfillment_method": args.get("fulfillment_method", ""),
        "estimated_minutes": random.randint(15, 45),
        "busy_level": random.choice(["low", "moderate", "high"]),
    },
    "apply_promo_code": lambda args: {
        "code": args.get("code", ""),
        "valid": True,
        "discount": 5.0,
        "discounted_total": args.get("cart_total", 0) - 5.0,
        "description": "满减优惠",
    },
    # --- order query ---
    "query_order": lambda args: {
        "order_id": args.get("order_id", ""),
        "status": random.choice(["confirmed", "preparing", "ready", "delivering"]),
        "items": [{"name": "宫保鸡丁", "quantity": 1}, {"name": "米饭", "quantity": 2}],
        "total": "$44.00",
    },
    "cancel_order": lambda args: {
        "order_id": args.get("order_id", ""),
        "status": "cancelled",
        "reason": args.get("reason", ""),
        "refund_amount": "$44.00",
    },
    "track_delivery": lambda args: {
        "order_id": args.get("order_id", ""),
        "status": "on_the_way",
        "rider_name": "李师傅",
        "rider_phone": "13900139000",
        "estimated_arrival": "约15分钟后到达",
    },
    "get_order_history": lambda args: {
        "orders": [
            {
                "order_id": "#ORD-12345",
                "date": "2026-05-20",
                "total": "$88.00",
                "status": "completed",
            },
            {
                "order_id": "#ORD-12346",
                "date": "2026-05-18",
                "total": "$126.00",
                "status": "completed",
            },
            {
                "order_id": "#ORD-12347",
                "date": "2026-05-15",
                "total": "$52.00",
                "status": "completed",
            },
        ]
    },
    # --- review ---
    "submit_review": lambda args: {
        "review_id": f"#REV-{random.randint(1000, 9999)}",
        "order_id": args.get("order_id", ""),
        "item_id": args.get("item_id", ""),
        "rating": args.get("rating", 5),
        "status": "published",
    },
    "get_reviews": lambda args: {
        "item_id": args.get("item_id", ""),
        "average_rating": 4.3,
        "total_reviews": 28,
        "reviews": [
            {"rating": 5, "comment": "非常好吃，下次还会点", "date": "2026-05-21"},
            {"rating": 4, "comment": "味道不错，稍微有点辣", "date": "2026-05-20"},
            {"rating": 5, "comment": "分量足，价格公道", "date": "2026-05-19"},
        ],
    },
    # --- exception / support ---
    "diagnose_order": lambda args: {
        "order_id": args.get("order_id", ""),
        "issue_found": True,
        "diagnosis": "订单配送超时，骑手定位异常",
        "suggested_action": "建议联系骑手或重新派单",
    },
    "check_payment_issue": lambda args: {
        "issue_found": False,
        "payment_id": args.get("payment_id", ""),
        "order_id": args.get("order_id", ""),
        "diagnosis": "支付系统正常运行，未发现异常",
    },
    "escalate_to_human": lambda args: {
        "ticket_id": f"#TKT-{random.randint(1000, 9999)}",
        "order_id": args.get("order_id", ""),
        "priority": args.get("priority", "normal"),
        "status": "queued",
        "message": "已转接人工客服，预计等待2分钟",
    },
    "reissue_order": lambda args: {
        "original_order_id": args.get("original_order_id", ""),
        "new_order_id": f"#ORD-{random.randint(10000, 99999)}",
        "modifications": args.get("modifications", {}),
        "status": "confirmed",
    },
    "compensate": lambda args: {
        "order_id": args.get("order_id", ""),
        "type": args.get("type", ""),
        "value": args.get("value", ""),
        "status": "issued",
        "message": "补偿已发放",
    },
    "report_quality_issue": lambda args: {
        "report_id": f"#RPT-{random.randint(1000, 9999)}",
        "order_id": args.get("order_id", ""),
        "issue_type": args.get("issue_type", ""),
        "status": "investigating",
        "message": "问题报告已提交，我们会尽快处理",
    },
    # --- transfers ---
    "transfer_to_ordering": lambda args: {
        "transferred_to": "ordering",
        "message": "已转接到点餐服务，有什么可以帮您的？",
    },
    "transfer_to_order_query": lambda args: {
        "transferred_to": "order_query",
        "message": "已转接到订单查询服务",
    },
    "transfer_to_menu_recommend": lambda args: {
        "transferred_to": "menu_recommend",
        "message": "已转接到菜品推荐服务",
    },
    "transfer_to_payment": lambda args: {
        "transferred_to": "payment",
        "message": "已转接到支付服务",
    },
    "transfer_to_review": lambda args: {
        "transferred_to": "review",
        "message": "已转接到评价服务",
    },
    "transfer_to_exception": lambda args: {
        "transferred_to": "exception",
        "message": "已转接到异常处理服务",
    },
    "transfer_to_reservation": lambda args: {
        "transferred_to": "reservation",
        "message": "已转接到预定服务",
    },
}

# 错误 / 边界场景 mock 结果，用于生成更具多样性的训练样本
MOCK_ERROR_RESULTS = {
    # --- reservation 错误 ---
    "check_availability_no_tables": lambda args: {
        "available": False,
        "options": [],
        "message": "该时段已无可用桌子，建议更换日期或时间",
    },
    "create_reservation_conflict": lambda args: {
        "error": "reservation_conflict",
        "message": f"{args.get('date', '')} {args.get('time', '')} 已有预定，请选择其他时段",
    },
    "get_reservation_not_found": lambda args: {
        "error": "not_found",
        "reservation_id": args.get("reservation_id", ""),
        "message": "预定不存在或已被取消",
    },
    "cancel_reservation_too_late": lambda args: {
        "error": "cancel_window_closed",
        "reservation_id": args.get("reservation_id", ""),
        "message": "预定距离现在不足2小时，无法免费取消，请联系客服",
    },
    "mark_arrival_no_show": lambda args: {
        "reservation_id": args.get("reservation_id", ""),
        "status": "no_show",
        "message": "预定已过期，已标记为未到",
    },
    # --- payment 错误 ---
    "create_payment_declined": lambda args: {
        "payment_id": None,
        "order_id": args.get("order_id", ""),
        "method": args.get("method", "credit_card"),
        "status": "declined",
        "message": "支付被拒绝，请检查卡片信息或更换支付方式",
    },
    "check_payment_status_failed": lambda args: {
        "payment_id": args.get("payment_id", ""),
        "status": "failed",
        "amount": "$85.00",
        "reason": "银行卡余额不足",
    },
    "refund_duplicate": lambda args: {
        "error": "duplicate_refund",
        "order_id": args.get("order_id", ""),
        "message": "该订单已有退款在处理中，请勿重复操作",
    },
    "add_tip_exceeded": lambda args: {
        "error": "tip_too_large",
        "order_id": args.get("order_id", ""),
        "message": "小费金额超过订单总额的50%，请确认",
    },
    # --- menu 边界 ---
    "get_menu_empty": lambda args: {
        "date": args.get("date", ""),
        "items": [],
        "message": "该日期暂无菜单数据",
    },
    "get_item_detail_unavailable": lambda args: {
        "item_id": args.get("item_id", ""),
        "name": "已下架",
        "available": False,
        "message": "该菜品已售罄或不在售",
    },
    "validate_modifiers_invalid": lambda args: {
        "valid": False,
        "errors": [{"group_id": "spice", "message": "辣度为必选项，请选择"}],
        "warnings": [],
    },
    "calculate_price_modifier_conflict": lambda args: {
        "error": "modifier_conflict",
        "message": "所选 modifier 组合不兼容，请重新选择",
    },
    # --- ordering 错误 ---
    "add_to_cart_out_of_stock": lambda args: {
        "error": "out_of_stock",
        "item_id": args.get("item_id", ""),
        "message": "该菜品今日已售罄",
    },
    "place_order_empty_cart": lambda args: {
        "error": "empty_cart",
        "message": "购物车为空，请先添加菜品",
    },
    "modify_order_locked": lambda args: {
        "error": "order_locked",
        "order_id": args.get("order_id", ""),
        "message": "订单已进入备菜流程，无法修改",
    },
    "validate_delivery_address_out_of_range": lambda args: {
        "valid": False,
        "in_service_area": False,
        "message": "该地址超出配送范围",
    },
    "apply_promo_code_expired": lambda args: {
        "code": args.get("code", ""),
        "valid": False,
        "discount": 0,
        "message": "优惠码已过期或已达到使用上限",
    },
    # --- order query 错误 ---
    "cancel_order_not_allowed": lambda args: {
        "order_id": args.get("order_id", ""),
        "error": "cancel_not_allowed",
        "message": "订单状态为 preparing，无法取消。如需取消请联系客服",
    },
    "track_delivery_stalled": lambda args: {
        "order_id": args.get("order_id", ""),
        "status": "stalled",
        "rider_name": None,
        "message": "配送异常：骑手长时间未移动，建议联系骑手或客服",
    },
    "get_order_history_empty": lambda args: {
        "orders": [],
        "message": "暂无历史订单记录",
    },
    # --- review 边界 ---
    "submit_review_duplicate": lambda args: {
        "error": "duplicate_review",
        "message": "该订单已提交过评价，每单限评一次",
    },
    # --- exception 错误 ---
    "diagnose_order_no_issue": lambda args: {
        "order_id": args.get("order_id", ""),
        "issue_found": False,
        "diagnosis": "订单运行正常，未发现异常",
    },
    "check_payment_issue_duplicate": lambda args: {
        "issue_found": True,
        "payment_id": args.get("payment_id", ""),
        "order_id": args.get("order_id", ""),
        "diagnosis": "检测到重复扣款",
        "suggested_action": "建议发起退款并联系支付服务商",
    },
    "escalate_to_human_high_priority": lambda args: {
        "ticket_id": f"#TKT-{random.randint(1000, 9999)}",
        "order_id": args.get("order_id", ""),
        "priority": "urgent",
        "status": "priority_queued",
        "message": "已标记为紧急，预计1分钟内响应",
    },
    "compensate_exceeded": lambda args: {
        "error": "compensation_limit_exceeded",
        "order_id": args.get("order_id", ""),
        "message": "该订单累计补偿已超过上限，需主管审批",
    },
    "report_quality_issue_food_safety": lambda args: {
        "report_id": f"#RPT-{random.randint(1000, 9999)}",
        "order_id": args.get("order_id", ""),
        "issue_type": "food_safety",
        "status": "urgent_investigation",
        "message": "食品安全投诉已标记为紧急，将在15分钟内响应",
    },
}
