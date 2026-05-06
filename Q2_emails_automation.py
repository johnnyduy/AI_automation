import json

def classify_email(email):
    text = (email["subject"] + " " + email["body"]).lower()

    if "giá" in text or "price" in text:
        return "sales"
    elif "báo cáo" in text or "report" in text:
        return "internal"
    elif "free money" in text or "click here" in text:
        return "spam"
    else:
        return "unknown"

def generate_reply(category, email):
    if category == "sales":
        return "Chào bạn, bên mình có cung cấp dịch vụ AI automation. Mình sẽ gửi báo giá chi tiết sớm nhất."
    
    elif category == "internal":
        return "Mình đã nhận được yêu cầu và sẽ gửi báo cáo trước deadline."
    
    elif category == "spam":
        return "Ignore"
    
    else:
        return "Cảm ơn email của bạn, mình sẽ phản hồi sớm."

def main():
    with open("emails.json", "r", encoding="utf-8") as f:
        emails = json.load(f)

    outputs = []

    for email in emails:
        category = classify_email(email)
        reply = generate_reply(category, email)

        outputs.append({
            "from": email["from"],
            "category": category,
            "reply": reply
        })

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(outputs, f, indent=2, ensure_ascii=False)

    print("Done!")

if __name__ == "__main__":
    main()