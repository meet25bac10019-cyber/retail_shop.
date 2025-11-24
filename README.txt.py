# biscuits,maggie,pens,soups
b1=int(input("enter the initial number biscuits bundles : "))
m1=int(input("enter the initial number of maggie cartoon sets : "))
p1=int(input("enter the initial number of pen bundels are present : "))
s1=int(input("enter the initial number of soup sets : "))
print()
b_s=0  #int(input("enter the number biscuits bundle sold today : "))
m_s=0  #=int(input("ente rthe number of maggie cartoon sets sold today : "))
p_s=0  #=int(input("enter the number of pen bundles sold today : "))
s_s=0    #int(input("enter the number of soap bundles sold today : "))
print()
l=int(input("enter the number of customers : "))
for i in range(0,l) :
    print("enter the product bought by the customer : ",i+1)
    a=int(input("enter the number of biscuits bought "))
    b=int(input("enter the maggie cartoons bought "))
    c=int(input("enter the pen bundles bought"))
    d=int(input("enter the soup sets bought "))
    b_s=b_s+a
    m_s=m_s+b
    p_s+=c
    s_s+=d
    print()
print()
print("total item sold is : ")
print ("biscuit bundles : ",b_s)
print ("maggie cartoons : ",m_s)
print ("pen bundles : ",p_s)
print ("soap sets : ",s_s)
print()
if b_s>b1 or m_s>m1 or p_s>p1 or s_s>s1:
    print("Error, THE NUMBER OF PACKETS SOLD CANT BE GREATER THA THE NUMBER OF PACKETS AVAILABLE")
else:
    def limit () :
        if b1-b_s<25 :
            print("at least ",25-b1+b_s," biscuit stock is required")
        else :
            print(b1-b_s," biscuits stock is left")
        if m1-m_s<25 :
            print("at least ",25-m1+m_s," maggie stock is required")
        else :
            print(m1-m_s," maggie stock is left")
        if p1-p_s<25 :
            print("at least ",25-p1+p_s," pen stock is required")
        else :
            print(p1-p_s," pen stock is left")
        if s1-s_s<25 :
            print("at least ",25-s1+s_s," soup stock is required")
        else :
            print(s1-s_s," soup stock is left")
    limit()
print()
if (b_s>=m_s and b_s>=p_s and b_s>=s_s) :
    print("biscuits are the best seller ")
if (m_s>=b_s and m_s>=p_s and m_s>=s_s) :
    print("maggie is the best seller ")
if (p_s>=b_s and p_s>=m_s and p_s>=s_s) :
    print("pen is the best seller ")
if (s_s>=b_s and s_s>=m_s and s_s>=p_s) :
    print ("soap is the best seller ")