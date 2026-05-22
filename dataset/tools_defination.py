TOOLS = [
    # review
    {
        "type": "function",
        "function": {
            "name": "submit_review",
            "description": "提交对订单中菜品的评价",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                    "item_id": {"type": "string", "description": "菜品ID"},
                    "rating": {
                        "type": "integer",
                        "description": "评分 1-5 星",
                        "minimum": 1,
                        "maximum": 5,
                    },
                    "overall_comment": {"type": "string", "description": "评价内容"},
                },
                "required": ["order_id", "rating"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_reviews",
            "description": "查看指定菜品的用户评价",
            "parameters": {
                "type": "object",
                "properties": {
                    "item_id": {"type": "string", "description": "菜品ID"},
                    "limit": {"type": "integer", "description": "返回评价数量"},
                },
                "required": ["item_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "查询指定时间是否有可用桌子。返回精确匹配、升桌或拼桌方案。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "日期 YYYY-MM-DD"},
                    "time": {"type": "string", "description": "时间 HH:MM"},
                    "party_size": {"type": "integer", "description": "人数"},
                },
                "required": ["date", "time", "party_size"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_reservation",
            "description": "创建预定。需提供日期、时间、人数、姓名、电话等信息。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string"},
                    "time": {"type": "string"},
                    "party_size": {"type": "integer"},
                    "name": {"type": "string", "description": "联系人姓名"},
                    "phone": {"type": "string", "description": "联系电话"},
                    "special_requests": {"type": "string", "description": "特殊要求"},
                    "preferred_table_id": {"type": "string", "description": "首选桌号"},
                },
                "required": ["date", "time", "party_size", "name", "phone"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_reservation",
            "description": "根据预定号查询预定详情。",
            "parameters": {
                "type": "object",
                "properties": {
                    "reservation_id": {"type": "string", "description": "预定号"}
                },
                "required": ["reservation_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_reservations_by_phone",
            "description": "根据手机号查询该手机号的所有预定记录。",
            "parameters": {
                "type": "object",
                "properties": {"phone": {"type": "string", "description": "手机号"}},
                "required": ["phone"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_reservation",
            "description": "取消指定预定。预定前 2 小时以上可免费取消。",
            "parameters": {
                "type": "object",
                "properties": {
                    "reservation_id": {"type": "string", "description": "预定号"}
                },
                "required": ["reservation_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "modify_reservation",
            "description": "修改预定内容（日期、时间、人数等）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "reservation_id": {"type": "string"},
                    "changes": {
                        "type": "object",
                        "description": "要修改的字段，可选 date/time/party_size/special_requests",
                    },
                },
                "required": ["reservation_id", "changes"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "mark_arrival",
            "description": "标记顾客已到店。可同时更新实际到店人数。",
            "parameters": {
                "type": "object",
                "properties": {
                    "reservation_id": {"type": "string", "description": "预定号"},
                    "actual_party_size": {
                        "type": "integer",
                        "description": "实际到店人数",
                    },
                },
                "required": ["reservation_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_payment",
            "description": "为指定订单创建支付请求",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                    "method": {
                        "type": "string",
                        "enum": ["credit_card", "debit_card", "cash", "apple_pay"],
                        "description": "支付方式",
                    },
                },
                "required": ["order_id", "method"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_payment_status",
            "description": "查询支付状态",
            "parameters": {
                "type": "object",
                "properties": {
                    "payment_id": {"type": "string", "description": "支付ID"},
                    "order_id": {
                        "type": "string",
                        "description": "订单ID（与 payment_id 二选一）",
                    },
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "refund",
            "description": "为指定订单发起退款",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                    "reason": {"type": "string", "description": "退款原因"},
                    "amount": {"type": "number", "description": "退款金额"},
                },
                "required": ["order_id", "reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_tip",
            "description": "为订单添加小费",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                    "tip_type": {
                        "type": "string",
                        "enum": ["percentage", "amount"],
                        "description": "小费类型：percentage 百分比 / amount 固定金额",
                    },
                    "value": {
                        "type": "number",
                        "description": "小费值：百分比数值或固定金额",
                    },
                },
                "required": ["order_id", "tip_type", "value"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_menu",
            "description": "获取指定日期的菜单。可按分类筛选。返回该日期可用的菜品列表。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                    "category_id": {
                        "type": "string",
                        "description": "可选，分类 ID 筛选",
                    },
                },
                "required": ["date"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_item_detail",
            "description": "获取菜品的详细信息，包括价格、描述、可选 modifier 等。",
            "parameters": {
                "type": "object",
                "properties": {
                    "item_id": {"type": "string", "description": "菜品 ID"},
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                },
                "required": ["item_id", "date"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "validate_modifiers",
            "description": "校验 modifier 选择是否合法（必选选齐、数量未超限、选项有效）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "item_id": {"type": "string", "description": "菜品 ID"},
                    "selections": {
                        "type": "object",
                        "description": "modifier 选择，格式 {group_id: [option_ids]}",
                    },
                },
                "required": ["item_id", "selections"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_price",
            "description": "计算菜品加 modifier 后的总价。",
            "parameters": {
                "type": "object",
                "properties": {
                    "item_id": {"type": "string", "description": "菜品 ID"},
                    "selections": {"type": "object", "description": "modifier 选择"},
                },
                "required": ["item_id", "selections"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_to_cart",
            "description": "将配置好的菜品加入购物车。",
            "parameters": {
                "type": "object",
                "properties": {
                    "item_id": {"type": "string", "description": "菜品 ID"},
                    "selections": {"type": "object", "description": "modifier 选择"},
                    "quantity": {"type": "integer", "description": "数量，默认 1"},
                    "special_instructions": {
                        "type": "string",
                        "description": "特殊要求",
                    },
                },
                "required": ["item_id", "selections", "quantity"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "place_order",
            "description": "提交购物车中的内容生成正式订单。",
            "parameters": {
                "type": "object",
                "properties": {
                    "note": {"type": "string", "description": "订单备注"},
                    "reservation_id": {
                        "type": "string",
                        "description": "关联预定 ID（堂食用）",
                    },
                },
                "required": ["note"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "modify_order",
            "description": "修改已生成的订单（如换菜、加菜）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单 ID"},
                    "changes": {"type": "object", "description": "修改内容"},
                },
                "required": ["order_id", "changes"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "set_fulfillment_method",
            "description": "设置取餐方式：自取/pickup、外卖/delivery、堂食/dine_in。",
            "parameters": {
                "type": "object",
                "properties": {
                    "method": {
                        "type": "string",
                        "enum": ["pickup", "delivery", "dine_in"],
                    },
                    "delivery_address": {
                        "type": "object",
                        "description": "外卖地址（仅 delivery 需要）",
                    },
                    "table_number": {
                        "type": "string",
                        "description": "桌号（仅 dine_in 需要）",
                    },
                },
                "required": ["method"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "validate_delivery_address",
            "description": "校验配送地址是否在服务范围内。",
            "parameters": {
                "type": "object",
                "properties": {
                    "address": {
                        "type": "object",
                        "properties": {
                            "street": {"type": "string"},
                            "city": {"type": "string"},
                            "state": {"type": "string"},
                            "zip": {"type": "string"},
                        },
                    }
                },
                "required": ["address"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "reorder",
            "description": "复现之前的订单内容到购物车。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "要复现的订单 ID"}
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "estimate_wait_time",
            "description": "预估当前订单的等待时间。",
            "parameters": {
                "type": "object",
                "properties": {
                    "fulfillment_method": {"type": "string", "description": "履约方式"}
                },
                "required": ["fulfillment_method"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "apply_promo_code",
            "description": "应用优惠码，返回折扣金额和折后价。",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "优惠码"},
                    "cart_total": {"type": "number", "description": "当前购物车总价"},
                },
                "required": ["code", "cart_total"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "query_order",
            "description": "查询指定订单的当前状态",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "订单ID，格式 #ORD-XXXXX",
                    },
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "取消指定订单（仅订单状态为 confirmed / delivered / cancelled 时可取消）",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                    "reason": {"type": "string", "description": "取消原因"},
                },
                "required": ["order_id", "reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "track_delivery",
            "description": "查询订单的配送进度和骑手信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单ID"},
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_history",
            "description": "获取用户的历史订单记录",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {"type": "integer", "description": "返回的订单数量"},
                },
                "required": ["limit"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_ordering",
            "description": "转接到点餐服务。处理菜单浏览、下单、修改订单、设置履约方式(自取/外卖/堂食)、再来一单(reorder)、优惠码等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_order_query",
            "description": "转接到订单查询服务。处理订单状态查询、配送跟踪、取消订单、历史订单等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_menu_recommend",
            "description": "转接到菜品推荐服务。处理口味推荐、每日特价、分类浏览、菜单搜索等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_payment",
            "description": "转接到支付服务。处理创建支付、查询支付状态、退款、小费等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_review",
            "description": "转接到评价服务。处理提交评价、查看评价等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_exception",
            "description": "转接到异常处理服务。处理订单异常、支付失败、食物质量投诉(冷/错/漏/安全/过敏)、重复扣款等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "transfer_to_reservation",
            "description": "转接到预定座位服务。处理座位查询、预定、修改、取消、到达标记等请求。",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_daily_specials",
            "description": "获取指定日期的特价推荐菜品",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                },
                "required": ["date"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "recommend_by_taste",
            "description": "根据口味标签、预算和过敏原推荐菜品",
            "parameters": {
                "type": "object",
                "properties": {
                    "taste_tags": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "口味标签，如 spicy, sweet, savory 等",
                    },
                    "budget_max": {
                        "type": "number",
                        "description": "预算上限（美元）",
                    },
                    "allergens_to_avoid": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "需避开的过敏原列表",
                    },
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                },
                "required": ["taste_tags"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_menu_by_category",
            "description": "按分类浏览菜品",
            "parameters": {
                "type": "object",
                "properties": {
                    "category_id": {"type": "string", "description": "分类ID"},
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                },
                "required": ["category_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_menu",
            "description": "按关键词搜索菜品",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "搜索关键词"},
                    "date": {"type": "string", "description": "日期，格式 YYYY-MM-DD"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "diagnose_order",
            "description": "诊断订单异常的原因，返回诊断结果和建议方案。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单 ID"}
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_payment_issue",
            "description": "检查支付问题，返回问题类型和推荐操作。",
            "parameters": {
                "type": "object",
                "properties": {
                    "payment_id": {"type": "string", "description": "支付 ID（可选）"},
                    "order_id": {"type": "string", "description": "订单 ID（可选）"},
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "escalate_to_human",
            "description": "将问题升级到人工客服。紧急问题 priority 设为 urgent。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单 ID"},
                    "reason": {"type": "string", "description": "升级原因"},
                    "priority": {"type": "string", "enum": ["normal", "urgent"]},
                },
                "required": ["order_id", "reason", "priority"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "reissue_order",
            "description": "重新生成订单（修改后重下单）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "original_order_id": {"type": "string", "description": "原订单 ID"},
                    "modifications": {"type": "object", "description": "修改内容"},
                },
                "required": ["original_order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "compensate",
            "description": "向用户提供补偿（优惠券、积分、退款等）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单 ID"},
                    "type": {
                        "type": "string",
                        "description": "补偿类型: coupon/credit/points",
                    },
                    "value": {"type": "string", "description": "补偿金额或描述"},
                    "reason": {"type": "string", "description": "补偿原因"},
                },
                "required": ["order_id", "type", "reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "report_quality_issue",
            "description": "记录食物质检投诉，生成报告编号。",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单 ID"},
                    "issue_type": {
                        "type": "string",
                        "description": "问题类型: cold_food/wrong_item/missing_item/food_safety/allergy",
                    },
                    "description": {"type": "string", "description": "问题描述"},
                    "affected_item_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "受影响的菜品 ID 列表",
                    },
                },
                "required": ["order_id", "issue_type", "description"],
            },
        },
    },
]
