#!/bin/bash

# Bajarilishi kerak bo'lgan buyruqlar ro'yxati (massiv)
commands=(
    "pip install -r requirements.txt"
    "python3 manage.py migrate"
    "python3 script1.py"
    "python3 script2.py"
)

echo "🚀 Loyihani ishga tushirish boshlandi..."
echo "--------------------------------------"

# For loop orqali har bir buyruqni aylanish
for cmd in "${commands[@]}"; do
    echo "🔄 Hozir bajarilmoqda: $cmd"
    
    # Buyruqni ishga tushirish
    eval $cmd

    # Buyruq muvaffaqiyatli tugaganini tekshirish ($? - oxirgi buyruq natijasi)
    if [ $? -eq 0 ]; then
        echo "✅ Bajarildi: $cmd"
    else
        echo "❌ Xatolik yuz berdi: $cmd"
        exit 1 # Xatolik bo'lsa scriptni to'xtatish
    fi
    echo "--------------------------------------"
done

echo "🎉 Barcha amallar muvaffaqiyatli yakunlandi!"
