import flet as ft
import os
import json 




def main(page: ft.Page):

    DOSYA_ADI = "kayitlar_json"   # dosya adını tutmak iç
    
    def verileri_yukle():
        if os.path.exists(DOSYA_ADI):
            with open(DOSYA_ADI,"r",encoding="utf-8") as f:
                return json.load(f)

        else:
            return {}


    def verileri_kaydet():
        with open(DOSYA_ADI,"w",encoding="utf-8") as f:
            json.dump(kayitlar,f,ensure_ascii=False,indent=4) # ascii türkçe karakter için indent 4 okunaklı yazım için



    programlar= {
    "1.Gün - Göğüs & Triceps":["Bench Press","Eğimli Dumbell Pres","Pec Deck Fly","Machine Press",
    "Cable Pushdown","Machine Dips","Overhead Dumbell Extension"],

    "2.Gün - Sırt & Biceps":[
        "Pull Up","Machine Row","Cable Row","Seated Row","Barbell Curl",
        "Incline Dumbell Curl","Preacher Curl"
    ],
    "3.Gün - Bacak & Omuz":[
        "5 dakika koşu","Squat","Cable External Rotasyon","Shoulder Press Machine",
        "Seated Overhead Press"
    ],
    
    
    }


    kayitlar = verileri_yukle()   # yapılan setleri tutacak os ve json

    hareket_alani=ft.Column(spacing=8)

    # görsel ögeler 

    secili_hareket_yazi = ft.Text("", size=16, weight=ft.FontWeight.BOLD, color="#3B82F6")
    kg_kutusu = ft.TextField(label="Ağırlık (kg)", width=165, border_color="#3B82F6")
    tekrar_kutusu = ft.TextField(label="Tekrar", width=165, border_color="#3B82F6")
    set_listesi = ft.Column(spacing=6)


# günleri verir sadece
    def gun_secildi(gun_adi):
        durum.value=f"{gun_adi} seçildi"
        hareket_alani.controls.clear()

        for sira, hareket in enumerate(programlar[gun_adi], start=1):
             hareket_karti = ft.Container(
                content=ft.Row(
                [
                     ft.Container(
                      content=ft.Text(str(sira), size=13, weight=ft.FontWeight.BOLD, color="#3B82F6"),
                      bgcolor="#1E293B",
                      padding=8,
                      border_radius=8,
                  ),
                   ft.Text(hareket, size=15, color="#E5E7EB"),
                ],
                spacing=12,
              ),
              bgcolor="#141820",
              padding=12,
              border_radius=10,
              width=350,
              ink=True,
              on_click=lambda e, secilen=hareket: hareket_secildi(secilen),
       )
             hareket_alani.controls.append(hareket_karti)


        page.update()


    def hareket_secildi(hareket_adi):
        secili_hareket_yazi.value=hareket_adi
        giris_alani.visible=True
        set_listesi.controls.clear()

        if hareket_adi in kayitlar:  # kayıtlar dolu mu boşmu kontrol ettik
            for set_yazisi in kayitlar[hareket_adi]:
             set_listesi.controls.append(ft.Text(set_yazisi,color="#E5E7EB"))


        page.update()


    def set_ekle(e):
        hareket=secili_hareket_yazi.value
        kg=kg_kutusu.value
        tekrar=tekrar_kutusu.value 

        if not kg or not tekrar:
            return
        elif hareket not in kayitlar:
            kayitlar[hareket] = []
            kayitlar[hareket].append(f"{kg}kg x {tekrar} tekrar")
            verileri_kaydet()
            hareket_secildi(hareket) # ekran güncellenmesi için çağırdık

    giris_alani = ft.Column(
    [
        secili_hareket_yazi,
        ft.Row([kg_kutusu, tekrar_kutusu], spacing=10),
        ft.FilledButton("+ Set Ekle", width=340, on_click=set_ekle),
        set_listesi,
    ],
    visible=False,
    spacing=10,
    )  




                      
           
               
     
         


    page.title = "Spor Takip"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 390
    page.window.height = 844
    page.padding=20
    page.bgcolor = "#15295D" # arka plan rengi
    page.scroll=ft.ScrollMode.AUTO

    baslik=ft.Text("...",size=28,weight=ft.FontWeight.BOLD,color="#FFFFFF" )
    durum=ft.Text("Hoşgeldiniz,Bugün hangi antrenman ile başlıyoruz??",size=14,color="#9CA3AF")

    page.add(baslik,durum) 


# verilen günün içine girince çıkan hareket kartlarını verir
    for gun_adi in programlar:
     hareket_sayisi = len(programlar[gun_adi])
     kart = ft.Container(
        content=ft.Row(
            [
                ft.Text(gun_adi, size=15, weight=ft.FontWeight.W_600, color="#F3F4F6"),
                ft.Text(f"{hareket_sayisi} hareket  ›", size=13, color="#3B82F6"),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        bgcolor="#171B24",
        padding=16,
        border_radius=12,
        width=350,
        ink=True,
        on_click=lambda e, secilen=gun_adi: gun_secildi(secilen),
    )
     
     page.add(kart)  
    page.add(ft.Divider(height=24, color="#232834"))  # karışmayı engeller
    page.add(hareket_alani)
    page.add(giris_alani)
    
    
    

    



    

ft.run(main)  # uygulamayı telefonu açar 







 
    




    