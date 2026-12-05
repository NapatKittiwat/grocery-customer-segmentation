# Sabai Grocer: ข้อมูลจำลองสำหรับ Customer Segmentation

> **ข้อมูลทั้งหมดเป็นข้อมูลสังเคราะห์ (synthetic)** สร้างด้วย `generate.py` (seed คงที่ รันซ้ำได้ผลเหมือนเดิม)
> Sabai Grocer เป็นบริษัทสมมติ ชื่อแบรนด์สินค้าทั้งหมดก็เป็นชื่อสมมติ ไม่ได้แทนบริษัทหรือบุคคลจริง
> ใน README ของ project ต้องเขียนบอกว่าใช้ข้อมูลจำลอง และ AI ช่วยสร้างข้อมูลชุดนี้

## สถานการณ์
Sabai Grocer เป็นเครือซูเปอร์มาร์เก็ตในไทย มี 12 สาขาและช่องทางออนไลน์ 1 ช่องทาง มีสมาชิกบัตร 4,000 คน
ข้อมูลครอบคลุม **1 ธ.ค. 2025 ถึง 30 พ.ย. 2026** (365 วัน) เวลาทั้งหมดเป็นเวลาไทย (Asia/Bangkok)
ให้ถือว่าวันที่วิเคราะห์คือ **1 ธ.ค. 2026**

ผู้ใช้ผลวิเคราะห์คือ **ทีม CRM ที่มีงบคูปองจำกัด** ปีหน้าเขาต้องตัดสินใจว่าจะส่งคูปองให้ใคร

## คำถามตั้งต้น (ปรับได้)
1. ลูกค้าแบ่งเป็นกลุ่มอะไรบ้าง แต่ละกลุ่มมีกี่คน และทำยอดขายกี่ % ของทั้งหมด
2. กลุ่มไหนกำลังจะหายไป และควรดึงกลับก่อน
3. คูปองทำให้ลูกค้าซื้อเพิ่มจริงไหม หรือแค่ให้ส่วนลดกับยอดที่จะได้อยู่แล้ว แยกตามกลุ่ม
4. ปีหน้างบคูปองควรไปที่กลุ่มไหน

## ไฟล์และความสัมพันธ์

```
stores ─┐
        ├─< transactions >─┬─< transaction_items >── products
customers ┘                │
   │                       └─< coupon_redemptions >── coupons >── campaigns
   └─< campaign_members >──────────────────────────────────────── campaigns
```

| ไฟล์ | แถว (ประมาณ) | 1 แถวคือ |
|---|---|---|
| `stores.csv` | 13 | สาขา 1 แห่ง |
| `products.csv` | 245 | สินค้า 1 รายการ |
| `customers.csv` | 4,003 | สมาชิก 1 คน |
| `transactions.csv` | 260,000 | ใบเสร็จ 1 ใบ (ขายหรือคืนของ) |
| `transaction_items.csv` | 1,460,000 | สินค้า 1 บรรทัดในใบเสร็จ |
| `campaigns.csv` | 8 | แคมเปญ 1 แคมเปญ |
| `coupons.csv` | 13 | คูปอง 1 แบบในแคมเปญ |
| `campaign_members.csv` | 11,200 | ลูกค้า 1 คนที่ถูกเลือกเข้าแคมเปญ 1 แคมเปญ |
| `coupon_redemptions.csv` | 1,900 | การใช้คูปอง 1 ครั้ง |

ไฟล์ใหญ่สุดมีขนาดประมาณ 49 MB จึงอัปโหลดผ่านหน้า BigQuery console (Create table → Upload) ได้ทีละไฟล์

## Data dictionary

### stores
| คอลัมน์ | ความหมาย |
|---|---|
| store_id | รหัสสาขา (`S99` = ออนไลน์) |
| store_name | ชื่อสาขา |
| region | ภูมิภาค |
| store_format | `hypermarket` / `supermarket` / `mini` / `online` |
| open_date | วันเปิดสาขา |

### products
| คอลัมน์ | ความหมาย |
|---|---|
| product_id | รหัสสินค้า |
| product_name | ชื่อสินค้า (แบรนด์ + สินค้า + ขนาด) |
| department | แผนก เช่น Fresh Produce, Baby, Ready Meals |
| brand | แบรนด์ (`Sabai Basics` = แบรนด์ของร้านเอง) |
| is_private_label | เป็นแบรนด์ของร้านเองหรือไม่ |
| list_price | ราคาป้ายปัจจุบัน (บาท) ราคาที่ขายจริงอยู่ใน `transaction_items.unit_price` |

### customers
| คอลัมน์ | ความหมาย |
|---|---|
| customer_id | รหัสสมาชิก |
| signup_date | วันสมัครสมาชิก |
| home_store_id | สาขาที่สมัคร |
| gender, birth_year, household_size, has_kids, income_band | ข้อมูลที่ลูกค้ากรอกเองตอนสมัคร (ไม่บังคับ) · income_band เป็นรายได้ต่อเดือน (บาท) |

### transactions
| คอลัมน์ | ความหมาย |
|---|---|
| transaction_id | รหัสใบเสร็จ |
| customer_id | รหัสสมาชิก (ว่าง = ลูกค้าที่ไม่ได้แสดงบัตรสมาชิก) |
| store_id | สาขาที่ซื้อ |
| channel | `in_store` / `online` |
| transaction_datetime | วันเวลาที่ซื้อ |
| payment_method | `cash` / `credit_card` / `promptpay_qr` / `e_wallet` / `refund` |
| transaction_type | `sale` = ขาย · `return` = คืนของ |
| basket_total | ยอดสุทธิของใบเสร็จ (บาท) = ผลรวม line_amount − ส่วนลดคูปอง |

### transaction_items
| คอลัมน์ | ความหมาย |
|---|---|
| transaction_id, line_no | บรรทัดที่เท่าไรของใบเสร็จ |
| product_id | สินค้า |
| quantity | จำนวน (ติดลบ = คืนของ) |
| unit_price | ราคาต่อชิ้น ณ วันที่ซื้อ |
| discount_amount | ส่วนลดโปรโมชันหน้าร้านของบรรทัดนี้ (ไม่รวมคูปอง) |
| line_amount | quantity × unit_price − discount_amount |

### campaigns
| คอลัมน์ | ความหมาย |
|---|---|
| campaign_id, campaign_name | แคมเปญ |
| start_date, end_date | ช่วงที่คูปองใช้ได้ (รวมวันสุดท้าย) |
| targeting_rule | วิธีเลือกลูกค้า: `top_spenders`, `families`, `lapsed`, `random_members`, `all_members` |
| has_control_group | มีกลุ่มควบคุมที่ไม่ได้รับคูปองหรือไม่ |

### coupons
| คอลัมน์ | ความหมาย |
|---|---|
| coupon_id, campaign_id | คูปองของแคมเปญไหน |
| discount_type | `amount` = ลดเป็นบาท · `percent` = ลดเป็น % (สูงสุด 300 บาท) |
| discount_value | มูลค่าส่วนลด |
| min_spend | ยอดซื้อขั้นต่ำ |
| department | ถ้ามีค่า แปลว่าส่วนลด % คิดจากยอดของแผนกนี้เท่านั้น |
| description | คำอธิบาย |

### campaign_members
| คอลัมน์ | ความหมาย |
|---|---|
| campaign_id, customer_id | ลูกค้าคนนี้ถูกเลือกเข้าแคมเปญนี้ |
| assigned_group | `treatment` = ได้รับคูปอง · `control` = ถูกเลือกแต่สุ่มให้ไม่ได้รับคูปอง |

### coupon_redemptions
| คอลัมน์ | ความหมาย |
|---|---|
| redemption_id | รหัสการใช้คูปอง |
| coupon_id, customer_id, transaction_id | ใช้คูปองไหน ใครใช้ ใช้ในใบเสร็จไหน |
| redeemed_at | เวลาที่ใช้ |
| discount_amount | ส่วนลดที่ได้จริง (บาท) |

## ข้อควรรู้ก่อนเริ่ม
- ข้อมูลชุดนี้จำลองให้เหมือนข้อมูลจริง จึง **มีปัญหาคุณภาพข้อมูลปนอยู่หลายจุด** ให้หาเองและเขียนบันทึกว่าเจออะไร จัดการยังไง ก่อนเริ่มวิเคราะห์
- โฟลเดอร์ `answer_key/` มีเฉลยว่าใส่ปัญหาอะไรไว้บ้าง และลูกค้าแต่ละคนจริงๆ อยู่กลุ่มไหน **อย่าเพิ่งเปิดจนกว่าจะวิเคราะห์เสร็จ** และห้ามโหลดเข้า BigQuery ไปพร้อมกับข้อมูลหลัก
- ผลที่ได้จากข้อมูลจำลองคือสิ่งที่คนสร้างข้อมูลใส่ไว้ จุดที่ต้องโชว์คือวิธีคิด SQL และการแปลผลเป็นข้อเสนอแนะ ไม่ใช่ตัวเลขที่ค้นพบ
