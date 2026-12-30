# Menü verisi: (ad, fiyat, açıklama, ekler). Fiyat ve malzeme brieften birebir.
G="Chicken $5 · Beef $5 · Guacamole $3"
K=[
("Appetizers","",[
("Hummus With Pita",15,"Homemade hummus served with pita bread",G),
("Nawabi Loaded Nachos",19,"Nachos topped with jalapeños, tomatoes, green onions and red pepper, served with salsa and sour cream",G),
("Peri-Peri Shrimps",20,"Breaded shrimps, deep fried, served with peri-peri sauce",""),
("Chilli Fried Calamari",20,"Calamari fritti served with spicy Thai sauce",""),
("Paneer Kurkure",18,"Paneer fried to perfection, served with chipotle and sour cream",""),
("Zingy Chicken Sliders",22,"Four delectable chicken sliders accompanied by a side of fries",""),
("TikTok Tacos",18,"3 tacos topped with jalapeños, tomatoes, onions, green onions, green pepper, served with salsa, sour cream and chipotle mayo",G),
("Gol Gappe Shots",16,"8 gol gappay with spiced potatoes with a shot of tangy water",""),
("Dumplings Momos",19,"8 dumplings stuffed with protein, onion, veggies and spices, steamed or fried","Chilli $2 · Chicken $2"),
("Chicken Tenders",19,"Come with fries and plum sauce",""),
]),
("Pizza and breads","",[
("Pizza Stick",18,"Italian ciabatta bread filled with marinara sauce, tomato, bell pepper, jalapeños and red onion, served with garlic sauce","Chicken $3 · Beef $3"),
("Cheese Twisted Bread",15,"Italian ciabatta bread filled with garlic spread and cheese",""),
("Chicken Pizza",24,"Green pepper, red onion, banana hot pepper, chicken, tomato sauce, mozzarella cheese",""),
("Shawarma Pizza",25,"Chilli sauce, red onion, green pepper, banana hot pepper, shawarma chicken, mozzarella cheese",""),
("Meat Lover Pizza",25,"Red onion, green peppers, banana hot pepper, chicken and beef pepperoni, beef bacon, tomato sauce, mozzarella cheese",""),
("Veggie Pizza",24,"Green pepper, red onion, banana hot pepper, tomato sauce, mozzarella cheese",""),
("Pesto Pizza",25,"Pesto sauce, green pepper, red onion, grilled chicken, mozzarella cheese",""),
]),
("Wings and fries","",[
("Divine Chicken Wings",19,"8 pieces of wings tossed in honey garlic, spicy Thai, BBQ, peri-peri or hot sauce",""),
("Yummy Loaded Fries",16,"Fries topped with jalapeños, tomatoes, green onions, red pepper, served with salsa, sour cream",""),
("Arcadian Poutine",18,"Crispy fries with cheese curds and gravy","Chicken $5 · Beef $5"),
("Beef Taco Fries",18,"",""),("Cheese Fries",15,"",""),("Masala Fries",9,"",""),("Peri Peri Fries",10,"",""),("Regular Fries",9,"",""),
]),
("Sizzlers","",[
("Sizzling Beef Short Ribs",39,"AAA beef short ribs marinated with spicy seasoning. Sides: fries, salad, rice or veggies",""),
("BBQ Chicken Sizzler",25,"Flame-grilled chicken breast with BBQ sauce",""),
("Honey Hot Chicken Sizzler",25,"Flame-grilled chicken breast with honey hot sauce",""),
("Veggie Paneer Sizzler",25,"Fresh vegetables and paneer, flame grilled, with sauce of your choice",""),
("Peri Peri Chicken Sizzler",25,"",""),("Peri Peri Veggie Paneer Sizzler",25,"",""),
]),
("Plates","",[
("Arcadian Mixed Plate",40,"Peri peri chicken, shawarma chicken, lamb chop 2 pieces, hummus, garlic sauce, rice, cucumber salad",""),
("Arcadian Mix Chicken Plate",29,"Peri peri chicken breast and shawarma chicken served with rice and salad",""),
("Peri Peri Chicken Plate",27,"Peri peri flavoured chicken served with rice and salad",""),
("Peri Peri Paneer Plate",24,"Peri peri flavoured paneer served with rice and salad",""),
("Peri Peri Shrimp Plate",28,"Grilled shrimps served with rice and salad",""),
("Chilli Chicken",24,"Breaded chicken tossed in chilli sauce, served with fried rice",""),
("Chowmein",18,"Noodles with chicken, sautéed ginger, garlic, carrot, cabbage, green pepper, green onion","Chicken $5"),
("Chicken Shawarma Plate",24,"Shawarma chicken, fattoush salad, rice, hummus, garlic sauce",""),
]),
("Pasta","Add to any pasta: veggie $4, chicken $5, beef $5, shrimp $8",[
("Alfredo Pasta",23,"Fettuccine cooked with Alfredo sauce","Shrimp $8"),
("Rosé Pasta",23,"Penne pasta cooked with creamy rosé sauce","Shrimp $8"),
("Pesto Pasta",23,"Penne pasta cooked with classic pesto sauce and homemade sauce","Shrimp $8"),
("Parmesan Chicken",28,"Breaded chicken breast topped with cheese and tomato sauce, served with spaghetti rosé sauce","Shrimp $8"),
]),
("Salad","Add to any salad: chicken $5, shrimps $6",[
("Special Pineapple Greek Salad",23,"Fresh pineapple, cucumber, red onion, red pepper, cherry tomatoes, feta cheese, Greek vinaigrette dressing","Shrimps $6"),
("Fattoush Salad",18,"Romaine lettuce, fresh vegetables, crispy pita, sumac dressing","Shrimps $6"),
("Greek Salad",18,"Romaine lettuce, red onion, tomatoes, olives, feta cheese, Greek vinaigrette dressing","Shrimps $6"),
("Caesar Salad",17,"Romaine lettuce, croutons, Parmesan cheese tossed in creamy Caesar dressing","Shrimps $6"),
]),
("Steak","Add to any steak: shrimp $8, lobster tail $30, sautéed mushrooms $5",[
("Veal Tomahawk Steak",65,"16 oz. Juicy flavourful steak seasoned with herbs, topped with creamy mushrooms, served with mashed potatoes","Shrimp $8 · Lobster tail $30"),
("Ribeye",50,"12 oz. Rich and marbled cut for bold flavours, served with your choice of side: fresh mixed vegetables, rice or salad","Shrimp $8 · Lobster tail $30"),
("Sirloin",50,"12 oz. Tender and lean steak grilled to perfection, served with fresh mixed vegetables, rice or salad","Shrimp $8 · Lobster tail $30"),
("Lamb Chops",49,"","Shrimp $8 · Lobster tail $30"),
]),
("Arcadian platters","",[
("Appetizer Platter",50,"A mix of 3 appetizers",""),
("Arcadian Chicken Platter",(("for 2",65),("for 4",120)),"Grilled chicken breast, wings, tenders, chicken leg",""),
("Arcadian Meat Platter",(("for 2",80),("for 4",160)),"Lamb chops, Arabian mandi, steak, sliders, tenders",""),
]),
("Four-Course Tasting","Includes 1 appetizer, 1 main, 1 dessert and 1 mocktail",[
("Tasting Course, No Beef",60,"",""),("Tasting Course, Steak Selection",80,"",""),
]),
("Seafood","",[
("Salmon Steak",42,"12 oz. Grilled Atlantic salmon steak served with fresh mixed vegetables, fries, salad or rice",""),
("Steak with Lobster Tail",80,"12 oz. New York steak, grilled lobster tail, garlic butter and fresh herbs, served with rice, salad or fries",""),
("Steak & Grilled Shrimp",62,"12 oz. New York steak and grilled shrimps, garlic butter, served with mixed vegetables, fries, salad or rice",""),
("Salmon and Lobster",70,"12 oz. salmon steak and lobster tail cooked with garlic butter and herbs, served with mixed vegetables, fries, salad or rice",""),
("Seafood Pasta",37,"Spaghetti pasta cooked with mussel, shrimp, scallop, fish and calamari in creamy rosé sauce",""),
]),
("Handhelds","",[
("Arcadian Cheese Burger",22,"6 oz beef patty, lettuce, tomato, onion, crispy onion, pickles, cheese, Arcadian sauce. Served with fries",""),
("Nashville Hot Chicken Sandwich",22,"Breaded chicken breast with Nashville hot sauce, lettuce, tomato, cheese and mayo",""),
("Crispy Chicken Wrap",22,"Crispy chicken tender, lettuce, tomato, onion, jalapeño, garlic sauce, white sauce",""),
("Royal Veggie Burger",22,"House-made veggie patty, lettuce, tomato, onion, pickles, cheese, Arcadian sauce. Served with fries",""),
("Grand Club Sandwich",22,"Tomato, cucumber, tandoori chicken breast, Arcadian sauce. Served with fries",""),
("Grilled Paneer Sandwich",22,"Our house-marinated and grilled paneer with lettuce, tomato and mayo, served on grilled ciabatta bread",""),
("Chicken Shawarma Wrap",22,"Lettuce, tomatoes, onion, pickles, garlic sauce, white sauce. Served with fries",""),
]),
("Desserts","",[
("Chocolate Lava Cake",19,"Hot chocolate lava cake served with vanilla ice cream",""),
("Mudd Cake",18,"Hot skillet, rich and moist chocolate Mudd cake served with vanilla ice cream and chocolate sauce",""),
("Gulab Jamun With Ice Cream",14,"2 hot gulab jamun with vanilla ice cream",""),
("New York Cheesecake",14,"New York cheesecake with strawberry dressing",""),
("Two Scoops Vanilla Ice Cream",8,"",""),
]),
("Fruit plate","",[("Fruit Plate",16,"Depends on the season and availability",""),("Dry Fruit Plate",19,"Depends on the season and availability","")]),
]
B=[
("Fusion mocktails","",[("Watermelon Blast",20,"",""),("Pineapple Blast",20,"",""),("Sunset Paradise",15,"",""),("The Arcadian Jewel",15,"",""),("Pomegranate Potion",12,"",""),("Spicy Guava",13,"",""),("Midnight Bliss",13,"",""),("Holiday Sangria",13,"",""),("Watermelon Wonder Wave",13,"",""),("Mojitos",13,"Mango, strawberry, pineapple, blueberry or mint","")]),
("Chilled mocktails","",[(n,13,"","") for n in("Lime Margarita","Strawberry Margarita","Piña Colada","Rosé Lychee Plump")]),
("Shakes","",[("Oreo Milkshake",13,"",""),("Mango Milkshake",12,"",""),("Ferrero Rocher Milkshake",15,"",""),("KitKat Milkshake",13,"",""),("Strawberry Milkshake",12,"",""),("Vanilla Milkshake",11,"",""),("Caramel Frappé",12,"",""),("Oreo Frappé",12,"","")]),
("Hot drinks","",[("Karak Chai",6,"",""),("Kashmiri Chai",6,"",""),("Cardamom Chai",6,"",""),("Green Tea or Black Tea Kettle",(("for 3",15),("for 4",20)),"",""),("Cup of Green Tea",5,"",""),("Cup of Black Tea",5,"",""),("Coffee",5,"",""),("Cappuccino",7,"",""),("Latte",7,"",""),("Americano",5,"",""),("Espresso",4,"","")]),
("Cold drinks","",[("Pop",4,"Coke, Diet Coke, Sprite, ginger ale, Orange Crush",""),("Barbican",6,"Peach, pineapple, pomegranate",""),("Red Bull",6,"",""),("Fresh Juice",6,"Orange, seasonal",""),("Sparkling Water",5,"",""),("Fiji Spring Water",5,"",""),("Regular Water Bottle",3,"","")]),
]
S=[("Classics",30,"Double Apple, Gum Mint, Lemon Mint, Orange Mint, Grape Mint"),("Premium",35,"Skyfall, Orange + Kiwi, Paan Kiwi, Mango Paan, Peach + Paan, Blueberry Mint, Paan Mint"),("Special",40,"Arcadian Special, Lady Luck, Jack Sparrow, Blue Lit, Lime Lit, Watermelon Lit, House Special"),("Premium fruit head",None,(("Pineapple Deluxe",75),("Orange",65),("Dragonfruit",65))),("Luxury shisha",99,"Cocoyaya Fly, Cocoyaya Wing, Ferrari Shisha"),("Extras",None,(("Extra Head",15),("Quasar Head Bowl",5),("Ice Pipe",5)))]
import re
# süzgeç: yalnızca yazan kelime
F=[("shrimp","Shrimp",r"\bshrimps?\b"),("lobster","Lobster",r"\blobster\b"),("shell","Calamari, mussel or scallop",r"\bcalamari\b|\bmussels?\b|\bscallops?\b"),("fish","Fish or salmon",r"\bfish\b|\bsalmon\b"),("cheese","Cheese or paneer",r"cheese\b|\bcheesecake\b|\bpaneer\b"),("cream","Cream or butter",r"\bcream\b|\bcreamy\b|\bbutter\b"),("mayo","Mayo",r"\bmayo\b")]
ACI=[("jalapeños",r"\bjalape[nñ]os?\b"),("spicy",r"\bspicy\b"),("chilli",r"\bchilli\b"),("hot sauce",r"\b(?:honey |nashville )?hot sauce\b"),("hot pepper",r"\bhot pepper\b"),("hot",r"\bnashville hot\b(?! sauce)")]
def etiket(ad,ac,ek):
    m=(ad+". "+ac).lower();e=ek.lower();t=[]
    for k,l,r in F:
        a=re.findall(r,m);b=re.findall(r,e)
        for w in dict.fromkeys(a):t.append((k,"Contains "+{"shrimps":"shrimp","mussels":"mussel","cheesecake":"cheese"}.get(w,w) if w!="creamy" else "Described as creamy"))
        if b and not a:t.append((k,{"shrimp":"Shrimp add-on","lobster":"Lobster add-on"}[k]))
    # aynı süzgeçte tekrar eden etiketi sadeleştir
    s=[];g=set()
    for k,x in t:
        if x=="Described as creamy" and any(q=="cream" and y!="Described as creamy" for q,y in t):continue
        if (k,x) not in g:g.add((k,x));s.append((k,x))
    a=[]
    for n,r in ACI:
        if re.search(r,m) and not(n=="hot" and "hot sauce" in a):a.append(n)
    if "chilli" in e:a.append("chilli add-on")
    return s,a
if __name__=="__main__":
    n=0;hep=""
    for g,_,L in K:
        for ad,f,ac,ek in L:
            n+=1;hep+=" "+ad+" "+ac+" "+ek+" "+_;s,a=etiket(ad,ac,ek)
            if s or a:print(f"{ad} | {', '.join(x for _k,x in s)} | {', '.join(a)}")
    print(n,sum(len(L) for _,_,L in B));print("geçmeyen:",[w for w in("nut","almond","peanut","egg","sesame","gluten","wheat","soy","dairy","milk","pistachio","tahini") if re.search(r"\b"+w+r"s?\b",hep.lower())])
