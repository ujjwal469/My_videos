import json, story
def ts(t): return f"{int(t//60)}:{int(t%60):02d}"
ch=[(0,"₹18,000 kahaan gaye?"),(8,"Credit card bill kaise kaam karta hai"),(14,"Total due vs minimum due"),(23,"Credit card ka byaaj kitna hota hai"),(28,"Interest-free period kab khatam hota hai"),(33,"Minimum due kyun banaya gaya"),(38,"Rahul ka case: poora hisaab"),(61,"RBI ki warning: saalon ka karz"),(82,"Priya ka tareeka: 15 saal se 33 mahine"),(92,"Minimum due aur CIBIL score"),(101,"Credit card debt se nikalne ke 5 kadam"),(107,"3 galatfehmiyan"),(116,"Aapka test"),(123,"Poori kahaani 3 line mein")]
chap="\n".join(f"{ts(0 if i==0 else story.LW[i][0][1])} {s}" for i,s in ch)
title="Credit Card Minimum Due Ka Sach: ₹18,000 Kahaan Gaye? | Hindi"
desc=f"""Credit card minimum due kya hota hai, aur sirf minimum due bharne se ₹50,000 ka udhaar 15 saal tak kaise chal sakta hai? Is video mein simple Hinglish mein poora hisaab, aur is jaal se nikalne ke 5 kadam.

Rahul ne ek saal mein ₹27,000 chukaye, par udhaar ghata sirf ₹9,000. Baaki paisa kahaan gaya? Case file kholte hain.

⏱️ Chapters
{chap}

📌 Example ke assumptions
- ₹50,000 ka bill, 3.5% mahina byaaj, minimum due 5% (kam se kam ₹200), koi naya kharcha nahi, GST aur fees nahi jode. Rakam round ki gayi hai.
- Sirf minimum due: lagbhag 183 mahine, kul lagbhag ₹1,44,000. Har mahine ₹2,500: 33 mahine, kul lagbhag ₹82,000. Har mahine ₹5,000: 12 mahine, kul lagbhag ₹60,000.
- Har card ka byaaj aur minimum due ka tareeka alag hota hai, apne card ki MITC dekhein. Step 5 ke loan rates sirf udaaharan hain.

📚 Sources
- RBI (Commercial Banks – Credit Cards and Debit Cards: Issuance and Conduct) Directions, 2025: minimum amount due, interest-free period, bill pe chetavni
- RBI data, October 2026: credit card kharcha ₹2.45 lakh crore (news reports, Nov 2026)

⚠️ Ye video sirf jaankari ke liye hai, financial advice nahi. Awaaz AI se banayi gayi hai.

Money Simply Told: paise ki baat, simple bhasha mein.

#CreditCard #MinimumDue #MoneySimplyTold"""
tags=["credit card minimum due","minimum due kya hota hai","credit card minimum amount due in hindi","credit card interest calculation hindi","credit card bill kaise bhare","minimum due vs total due","credit card debt se kaise nikle","minimum due cibil score","credit card ka byaaj","क्रेडिट कार्ड मिनिमम ड्यू","Money Simply Told"]
D="/home/claude/my_videos/videos/2026-12-09-credit-card-minimum-due"
import os,shutil; os.makedirs(D,exist_ok=True)
json.dump(dict(title=title,description=desc,tags=tags,category="EDUCATION",privacy="private",thumbnail_text="₹18,000 GAYAB!"),open(D+"/youtube_meta.json","w"),ensure_ascii=False,indent=2)
open(D+"/script.txt","w").write("\n".join(story.CAPS)+"\n")
def st(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
open(D+"/captions.srt","w").write("\n".join(f"{k+1}\n{st(a)} --> {st(b)}\n{s}\n" for k,(a,b,s) in enumerate(story.CH)))
shutil.copy("out/thumbnail.png",D+"/thumbnail.png"); print(desc,len(title),len(desc),sum(map(len,tags)))
