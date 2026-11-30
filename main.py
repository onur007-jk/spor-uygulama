import flet as ft


def main(page: ft.Page):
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

    hareket_alani=ft.Column(spacing=8)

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
       )
             hareket_alani.controls.append(hareket_karti)


        page.update()

    

        
         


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
    
    
    

    



    

ft.run(main)  # uygulamayı telefonu açar 
# şununla telefonu aç python main.py






   
    




    