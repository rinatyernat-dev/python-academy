PYTHON ACADEMY — САБАҚ МӘТІНДЕРІН ЖАҢАРТУ

1. ZIP архивті ашыңыз.
2. Ішіндегі academy папкасын өз жобаңыздың түбір папкасына көшіріңіз:
   C:\Users\user\python-academy
   Windows сұраса, файлдарды біріктіруге/ауыстыруға рұқсат беріңіз.
3. CMD ашып, жоба папкасына өтіңіз:
   cd /d "%USERPROFILE%\python-academy"
4. Виртуалды ортаны іске қосыңыз:
   venv\Scripts\activate
5. Сабақ мәтіндерін жаңартыңыз:
   python manage.py update_lesson_content

Команда 22 тақырыптың content өрісін жаңартады. video_url өрісіне тимейді.
Егер команда кейбір slug-тарды таппаса, әкімшілік панельден тақырыптардың бар-жоғын тексеріңіз.

ВИДЕО ҚОСУ:
1. Серверді іске қосыңыз: python manage.py runserver
2. http://127.0.0.1:8000/admin/ мекенжайына әкімші аккаунтымен кіріңіз.
3. "Сабақ тақырыптары" бөлімінен тақырыпты ашыңыз.
4. "Видеоның embed сілтемесі" өрісіне YouTube embed URL енгізіңіз.
   Мысалы: https://www.youtube.com/embed/VIDEO_ID
   Егер видео сілтемесі https://www.youtube.com/watch?v=AbCd1234 болса,
   embed нұсқасы: https://www.youtube.com/embed/AbCd1234
5. "Сақтау" батырмасын басыңыз.
