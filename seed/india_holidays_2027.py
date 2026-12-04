# India central government holidays 2027, from DoPT OM F.No.12/2/2023-JCA (July 2026).
# Weekdays computed here, not copied from the OCR text.
import datetime as dt
G=[("Republic Day",1,26),("Id-ul-Fitr",3,10),("Holi",3,23),("Good Friday",3,26),("Ram Navami",4,15),
("Mahavir Jayanti",4,19),("Id-ul-Zuha (Bakrid)",5,17),("Buddha Purnima",5,20),("Muharram",6,16),
("Independence Day",8,15),("Milad-un-Nabi or Id-e-Milad (Prophet Mohammad's Birthday)",8,15),
("Janmashtami (Vaishnav)",8,25),("Mahatma Gandhi's Birthday",10,2),("Dussehra (Vijaya Dashmi)",10,9),
("Diwali (Deepavali)",10,29),("Guru Nanak's Birthday",11,14),("Christmas Day",12,25)]
R=[("New Year's Day",1,1),("Makar Sankranti / Magha Bihu",1,14),("Pongal, Guru Gobind Singh's Birthday",1,15),
("Sri Panchami, Basant Panchami",2,11),("Shivaji Jayanti",2,19),("Guru Ravi Das's Birthday",2,20),
("Swami Dayananda Saraswati's Birthday",3,2),("Jamat-Ul-Vida",3,5),("Maha Shivratri",3,6),
("Holika Dahan, Dolyatra",3,22),("Easter Sunday",3,28),("Chaitra Sukladi / Gudi Padava / Ugadi / Cheti Chand / 1st Navratra",4,7),
("Vaisakhi / Vishu / Meshadi (Tamil New Year's Day)",4,14),("Vaisakhadi (Bengal) / Bahag Bihu (Assam)",4,15),
("Guru Rabindranath Tagore's Birthday",5,9),("Rath Yatra",7,5),("Parsi New Year's Day / Navroz",8,15),
("Raksha Bandhan",8,17),("Ganesh Chaturthi / Vinayaka Chaturthi",9,4),("Onam or Thiru Onam Day",9,12),
("Dussehra (Saptami)",10,6),("Dussehra (Mahashtami)",10,7),("Dussehra (Mahanavmi)",10,8),
("Maharishi Valmiki's Birthday",10,15),("Karaka Chaturthi (Karwa Chauth)",10,18),("Naraka Chaturdasi",10,28),
("Govardhan Puja",10,30),("Bhai Duj",10,31),("Pratihar Shashthi or Surya Shashthi (Chhath Puja)",11,4),
("Guru Teg Bahadur's Martyrdom Day",11,24),("Hazarat Ali's Birthday",12,12),("Christmas Eve",12,24)]
def rows(L):
    out=[]
    for n,m,d in L:
        x=dt.date(2027,m,d); out.append(f"| {n} | {x.strftime('%A')}, {x.day} {x.strftime('%B')} 2027 |")
    return "\n".join(out)
wk=[n for n,m,d in G if dt.date(2027,m,d).weekday()>=5]
print("weekend gazetted:",wk)
import sys
body=open(sys.argv[1]).read().replace("{{G}}",rows(G)).replace("{{R}}",rows(R))
open(sys.argv[2],"w").write(body)
