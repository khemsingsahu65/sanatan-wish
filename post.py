# रोज़ Facebook Page पर त्योहार की उल्टी गिनती पोस्ट करता है
import os, sys, json, datetime as dt
import urllib.request, urllib.parse, urllib.error

LINK = "https://khemsingsahu65.github.io/sanatan-wish/?fest="
# index.html वाली तारीख़ें। नया साल, गणतंत्र और स्वतंत्रता दिवस हर साल अपने-आप
FIXED = [("newyear", "नववर्ष", 1, 1), ("republic", "गणतंत्र दिवस", 1, 26),
         ("independence", "स्वतंत्रता दिवस", 8, 15)]
DATED = [("makar", "मकर संक्रांति", "2027-01-15"), ("vasant", "वसंत पंचमी", "2027-02-11"),
         ("shivratri", "महाशिवरात्रि", "2027-03-06"), ("holi", "होली", "2027-03-22"),
         ("navratri", "नवरात्रि", "2027-04-07"), ("ramnavami", "राम नवमी", "2027-04-15"),
         ("hanuman", "हनुमान जयंती", "2027-04-20"), ("guru", "गुरु पूर्णिमा", "2027-07-18"),
         ("rakhi", "रक्षाबंधन", "2027-08-17"), ("janmashtami", "श्रीकृष्ण जन्माष्टमी", "2027-08-25"),
         ("ganesh", "गणेश चतुर्थी", "2027-09-04"), ("navratri", "नवरात्रि", "2027-09-30"),
         ("dussehra", "विजयादशमी", "2027-10-09"), ("diwali", "दीपावली", "2027-10-29")]

def next_fest(today):
    found = [(dt.date.fromisoformat(d), k, n) for k, n, d in DATED]
    for k, n, m, day in FIXED:
        found += [(dt.date(y, m, day), k, n) for y in (today.year, today.year + 1)]
    date, key, name = min(f for f in found if f[0] >= today)
    return (date - today).days, key, name

def message(today):
    days, key, name = next_fest(today)
    if days == 0:
        line = f"🎉 {name} की हार्दिक शुभकामनाएँ! 🙏"
    elif days == 1:
        line = f"⏳ कल {name} है!"
    else:
        line = f"⏳ {name} में {days} दिन बाकी!"
    return line + "\n\nअपने नाम से अपनों को शुभकामना भेजिए 👇", LINK + key

if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date()
    text, link = message(today)
    print(text, link, sep="\n")
    page, token = os.getenv("FB_PAGE_ID"), os.getenv("FB_PAGE_TOKEN")
    if not page or not token:
        sys.exit("FB_PAGE_ID या FB_PAGE_TOKEN नहीं मिला, इसलिए पोस्ट नहीं हुई।")
    data = urllib.parse.urlencode({"message": text, "link": link, "access_token": token}).encode()
    try:
        with urllib.request.urlopen(f"https://graph.facebook.com/{page}/feed", data, timeout=30) as r:
            print("पोस्ट हो गई:", json.load(r).get("id"))
    except urllib.error.HTTPError as e:
        sys.exit("Facebook ने मना किया: " + e.read().decode())
