#!/bin/bash

# Bajarilishi kerak bo'lgan buyruqlar ro'yxati (massiv)
commands=(
    "virtualenv venv"
    "source venv/bin/activate"
    "pip install -r requirements.txt"
    "python manage.py migrate"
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
