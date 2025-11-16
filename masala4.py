ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

ikkalasi = ali.intersection(vali)
faqat_ali = ali.difference(vali)

print("Ikkalasi ham borgan:", ikkalasi)
print("Faqat Ali borgan:", faqat_ali)
