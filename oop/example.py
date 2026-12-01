
class Uchenik:

    # 1. Атрибути
    def __init__(self, ime, ryst, cvqt_kosa, cvqt_ochi, teglo, godini):
        self.ime = ime
        self.ryst = ryst
        self.cvqt_kosa = cvqt_kosa
        self.cvqt_ochi = cvqt_ochi
        self.teglo = teglo
        self.godini = godini

    # 2. Методи
    def hodi_na_uchilishte(self):
        print(self.ime, "ходи на училище.")

    def aktiven_v_uchilishte(self):
        print(self.ime, "участва активно в училище.")

    def domakinska_rabota(self):
        print(self.ime, "върши домакинска работа.")

    def pishe_domashni(self):
        print(self.ime, "пише домашни.")


# 3. Създаване на обекти
Ivan = Uchenik("Иван", 180, "кафява", "сини", 75, 17)
Ivanka = Uchenik("Иванка", 165, "руса", "зелени", 55, 16)
Pesho = Uchenik("Пешо", 175, "черна", "кафяви", 80, 18)


# 4. Извеждане на информация за учениците
print("Информация за Иван:")
print(Ivan.ime, Ivan.ryst, Ivan.cvqt_kosa, Ivan.cvqt_ochi, Ivan.teglo, Ivan.godini)

print("Информация за Иванка:")
print(Ivanka.ime, Ivanka.ryst, Ivanka.cvqt_kosa, Ivanka.cvqt_ochi, Ivanka.teglo, Ivanka.godini)

print("Информация за Пешо:")
print(Pesho.ime, Pesho.ryst, Pesho.cvqt_kosa, Pesho.cvqt_ochi, Pesho.teglo, Pesho.godini)


# 5. Извикване на методите

Ivan.hodi_na_uchilishte()
Ivan.aktiven_v_uchilishte()
Ivan.domakinska_rabota()
Ivan.pishe_domashni()

Ivanka.hodi_na_uchilishte()
Ivanka.aktiven_v_uchilishte()
Ivanka.domakinska_rabota()
Ivanka.pishe_domashni()

Pesho.hodi_na_uchilishte()
Pesho.aktiven_v_uchilishte()
Pesho.domakinska_rabota()
Pesho.pishe_domashni()

