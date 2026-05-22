TEST_CASES = [
    {
        "prompt": "帮我查一下2026年5月22号晚上7点，4个人有没有桌位",
        "tools": ["check_availability", "create_reservation"],
    },
    {
        "prompt": "我想看看今天的菜单，然后帮我推荐辣的菜，预算是50美元",
        "tools": ["get_menu", "recommend_by_taste", "get_daily_specials"],
    },
    {
        "prompt": "帮我下一个订单，要一份宫保鸡丁，备注少放辣",
        "tools": ["get_item_detail", "add_to_cart", "place_order"],
    },
    {
        "prompt": "查询订单 #ORD-12345 的状态，如果还在配送中帮我跟踪一下",
        "tools": ["query_order", "track_delivery", "cancel_order"],
    },
    {
        "prompt": "我想对订单 #ORD-88888 里的宫保鸡丁打5星好评，太好吃了",
        "tools": ["submit_review", "get_reviews", "query_order"],
    },
    {
        "prompt": "帮我用信用卡支付订单 #ORD-12345，然后加10%的小费",
        "tools": ["create_payment", "add_tip", "check_payment_status"],
    },
    {
        "prompt": "我要取消预定 #RES-12345，然后再查一下我手机号13800138000下的所有预定",
        "tools": ["cancel_reservation", "get_reservations_by_phone", "get_reservation"],
    },
    {
        "prompt": "订单 #ORD-55667 的菜送错了，我要投诉并要求退款",
        "tools": [
            "report_quality_issue",
            "refund",
            "diagnose_order",
            "escalate_to_human",
        ],
    },
    {
        "prompt": "帮我查一下配送地址 123 Main St, New York, NY 10001 在不在服务范围内，然后把取餐方式设为外卖",
        "tools": [
            "validate_delivery_address",
            "set_fulfillment_method",
            "estimate_wait_time",
        ],
    },
    {
        "prompt": "我想再来一单 #ORD-11111，然后用优惠码 SAVE10 看能不能打折",
        "tools": ["reorder", "apply_promo_code", "place_order"],
    },
    # --- 修改预定 ---
    {
        "prompt": "帮我把预定 #RES-12345 的日期改成5月23号，时间改到晚上8点，人数增加到6个",
        "tools": ["modify_reservation", "get_reservation"],
    },
    # --- 到店标记 ---
    {
        "prompt": "我到餐厅门口了，帮我标记预定 #RES-12345 已到店，实际来了3个人",
        "tools": ["mark_arrival", "get_reservation"],
    },
    # --- modifier 验证 + 价格计算 ---
    {
        "prompt": "帮我查一下 ITEM_001 辣度选中辣、份量选大份行不行，再算下最终多少钱",
        "tools": ["get_item_detail", "validate_modifiers", "calculate_price"],
    },
    # --- 历史订单 ---
    {
        "prompt": "帮我查一下我的历史订单记录，看看最近5单",
        "tools": ["get_order_history"],
    },
    # --- 修改订单 ---
    {
        "prompt": "订单 #ORD-12345 帮我把里面的麻婆豆腐换成水煮牛肉",
        "tools": ["modify_order", "query_order", "get_item_detail"],
    },
    # --- 按分类浏览菜单 ---
    {
        "prompt": "帮我看看今天汤品类有什么菜可以选",
        "tools": ["get_menu_by_category", "get_menu"],
    },
    # --- 搜索菜单 ---
    {
        "prompt": "帮我在菜单里搜一下有没有'水煮'相关的菜",
        "tools": ["search_menu", "get_item_detail"],
    },
    # --- 支付问题诊断 ---
    {
        "prompt": "我订单 #ORD-12345 好像被重复扣款了，帮我查查支付出了什么问题",
        "tools": ["check_payment_issue", "check_payment_status", "query_order"],
    },
    # --- 重新下单 ---
    {
        "prompt": "订单 #ORD-12345 配送有问题，帮我把原订单的辣度改成微辣重新下一单",
        "tools": ["reissue_order", "query_order", "get_item_detail"],
    },
    # --- 补偿 ---
    {
        "prompt": "订单 #ORD-12345 送餐严重超时了，给顾客发一张20美元的优惠券作为补偿",
        "tools": ["compensate", "query_order"],
    },
    # --- 转接异常处理 ---
    {
        "prompt": "我在菜里发现了异物，这太严重了我要投诉食品安全问题",
        "tools": ["transfer_to_exception", "report_quality_issue", "escalate_to_human"],
    },
    # --- 转接预定 ---
    {
        "prompt": "你好，我想预订一个8人的大桌，帮我转到预定服务",
        "tools": ["transfer_to_reservation", "check_availability"],
    },
    # --- 转接点餐 ---
    {
        "prompt": "我想看看菜单然后点几个菜，帮我转接到点餐服务",
        "tools": ["transfer_to_ordering", "get_menu", "add_to_cart"],
    },
    # --- 转接订单查询 ---
    {
        "prompt": "我有个订单不知道状态怎么样了，帮我转到订单查询服务查一下",
        "tools": ["transfer_to_order_query", "query_order"],
    },
    # --- 转接菜品推荐 ---
    {
        "prompt": "不知道今天吃什么好，帮我转到菜品推荐服务给我推荐几个",
        "tools": ["transfer_to_menu_recommend", "recommend_by_taste"],
    },
    # --- 转接支付 ---
    {
        "prompt": "我要给我的订单付款，帮我转到支付服务",
        "tools": ["transfer_to_payment", "create_payment"],
    },
    # --- 转接评价 ---
    {
        "prompt": "今天吃的菜很好吃，帮我转到评价服务我要给好评",
        "tools": ["transfer_to_review", "submit_review", "get_reviews"],
    },
    # --- 综合: 手机号查预定 + 修改 ---
    {
        "prompt": "我用手机号13800138000查一下我的预定，然后把5月22号那天的预定时间改到晚上8点半",
        "tools": ["get_reservations_by_phone", "modify_reservation", "get_reservation"],
    },
    # --- 综合: 点餐 + 支付 + 小费 ---
    {
        "prompt": "帮我点一份 ITEM_001 大份中辣，用信用卡支付，再加15%小费",
        "tools": ["get_item_detail", "add_to_cart", "create_payment", "add_tip", "place_order"],
    },
    # --- 综合: 配送跟踪 + 等待时间 ---
    {
        "prompt": "我点的是外卖，帮我看看还要等多久，骑手现在到哪了",
        "tools": ["estimate_wait_time", "track_delivery", "query_order"],
    },
    # --- 综合: 确诊订单异常 + 退款 + 升级 ---
    {
        "prompt": "订单 #ORD-55667 少了一个菜，帮我查下怎么回事，然后退款并升级到人工",
        "tools": ["diagnose_order", "refund", "escalate_to_human", "query_order"],
    },
]
