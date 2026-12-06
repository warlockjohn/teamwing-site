#!/usr/bin/env python3
# Сборка сайта TeamWing: python3 _build.py
# Тексты — в T ниже (ru / en / kk). Файлы с «_» в начале GitHub Pages не публикует.
import html
import os

EMAIL = 'teamwing.app@gmail.com'
BETA = 'https://testflight.apple.com/join/mYE8m84q'  # публичная ссылка TestFlight; пусто — кнопка не показывается
UPDATED = {'ru': '6 декабря 2026', 'en': 'December 6, 2026', 'kk': '2026 жылғы 6 желтоқсан'}
LANGS = ['ru', 'en', 'kk']
LANG_LABEL = {'ru': 'Рус', 'en': 'Eng', 'kk': 'Қаз'}
BASE = '/teamwing-site/'  # сайт живёт в подпапке warlockjohn.github.io/teamwing-site

ICONS = {
    'users': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6.5 6.5 0 0 1 3.5 6"/></svg>',
    'cal': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2"/></svg>',
    'check': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="m8 12 3 3 5-6"/></svg>',
    'coin': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/></svg>',
    'trophy': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H4.5a3 3 0 0 0 3.5 4M16 6h3.5a3 3 0 0 1-3.5 4M12 13v4M8 21h8M9 17h6v4H9z"/></svg>',
    'cloud': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 18a4.5 4.5 0 0 1-.5-9A6 6 0 0 1 18 8.5a4.5 4.5 0 0 1-.5 9.5z"/><path d="M12 11v5M9.5 13.5 12 11l2.5 2.5"/></svg>',
    'lock': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
}

T = {
    'ru': {
        'title': 'TeamWing — кабинет тренера любительской команды',
        'desc': 'Приложение для тренера любительской команды на iPhone: состав, расписание, посещаемость, оплаты и статистика матчей. Данные хранятся на телефоне или на сервере в Казахстане.',
        'h1': 'Вся команда — в одном телефоне',
        'lead': 'Состав, тренировки, посещаемость, взносы и статистика матчей. Без таблиц, тетрадок и пересчётов в чате.',
        'badge': 'Стать тестером',
        'badge_small': 'Бета в TestFlight · для iPhone',
        'soon': 'Бета в TestFlight — по приглашению',
        'note': 'Для iPhone. Интерфейс — на русском и английском.',
        'feat_h': 'Что умеет TeamWing',
        'feat': [
            ('users', 'Игроки и составы', 'Карточки игроков с номерами и позициями, звенья и варианты состава — перетаскиванием.'),
            ('cal', 'Расписание', 'Тренировки по дням недели, переносы и отмены отдельных занятий.'),
            ('check', 'Посещаемость', 'Отметки за пару касаний — видно, кто ходит, а кто пропускает.'),
            ('coin', 'Взносы и долги', 'Услуги и абонементы, начисления за месяц, полные и частичные оплаты, фонд и казначей.'),
            ('trophy', 'Матчи и статистика', 'Результаты товарищеских игр, голы, передачи, штрафы и вратари.'),
            ('cloud', 'Резервные копии', 'Вся команда в одном файле — сохраните в iCloud Drive и восстановите на другом телефоне.'),
        ],
        'priv_h': 'Данные команды под защитой',
        'priv': 'Без рекламы и аналитики. Без аккаунта база хранится только на телефоне тренера. Аккаунт нужен, чтобы подключить ассистентов и игроков, — тогда данные хранятся на сервере в Казахстане.',
        'why_h': 'Почему TeamWing',
        'why': 'Приложение сделал в Алматы разработчик, который почти 20 лет занимается финансовыми системами, — для знакомой любительской команды. Задача простая: чтобы тренер не держал команду в голове и в пяти разных чатах.',
        'nav_privacy': 'Конфиденциальность',
        'nav_support': 'Поддержка',
        'nav_delete': 'Удаление аккаунта',
        'delete_title': 'Удаление аккаунта',
        'delete_lead': 'Как удалить аккаунт TeamWing и связанные с ним данные.',
        'delete': [
            ('Через приложение', '<ol><li>Откройте TeamWing и войдите в аккаунт.</li><li>Тренер или ассистент: «Настройки» → «Аккаунт» → «Удалить аккаунт». Игрок: вкладка «Я» → «Удалить аккаунт».</li><li>Подтвердите удаление.</li></ol>'),
            ('Без приложения', '<p>Напишите на <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> с адреса, к которому привязан аккаунт, с темой «Удаление аккаунта». Мы удалим аккаунт и данные в течение 30 дней и ответим на письмо.</p>'),
            ('Что удаляется', '<ul><li>Аккаунт и адрес почты.</li><li>Если вы тренер-владелец — команда и все её данные на сервере: игроки, расписание, посещаемость, матчи, финансы, ответы игроков. Ассистенты и игроки теряют доступ к команде.</li><li>Если вы ассистент или игрок — ваше участие в команде и ваши ответы «Буду / Не смогу».</li></ul>'),
            ('Что остаётся', '<ul><li>Резервные копии сервера и журналы — не дольше 7 дней, зашифрованные резервные копии у технических подрядчиков — не дольше 60 дней; затем удаляются автоматически.</li><li>Данные на вашем телефоне — до удаления приложения. Копия команды у тренера-владельца остаётся на его телефоне и работает без сервера.</li><li>Сведения об игроке, которые тренер внёс в свою команду (имя, номер, телефон и т. п.), — это данные команды тренера. Чтобы их удалить, обратитесь к тренеру или напишите нам.</li></ul>'),
        ],
        'nav_home': 'Главная',
        'made': 'Сделано в Алматы',
        'privacy_title': 'Политика конфиденциальности',
        'updated': 'Обновлено',
        'privacy': [
            ('', '<p class="hi"><b>Коротко:</b> TeamWing можно пользоваться без аккаунта — тогда всё, что вы вносите, хранится только на вашем телефоне. Если тренер входит в аккаунт, данные команды хранятся ещё и на сервере TeamWing в Казахстане (Алматы), чтобы тренер, ассистенты и игроки видели одно и то же. Рекламы, аналитики и продажи данных нет.</p>'),
            ('Кто отвечает за данные', '<p>Владелец приложения и оператор сервера — Yevgeniy Avdonin, Алматы, Казахстан. Связь: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
            ('Два режима работы', '<p><b>Без аккаунта.</b> Всё, что вносит тренер, хранится в файле внутри приложения на телефоне. Приложение не обращается к серверу, разработчик не имеет доступа к этим данным.</p><p><b>С аккаунтом.</b> Данные команды хранятся на телефоне и на сервере TeamWing. Сервер нужен, чтобы синхронизировать данные между устройствами тренера и ассистентов, а игроки видели своё расписание и отвечали «Буду / Не смогу». Вход — по коду, который приходит на почту; пароль не нужен.</p>'),
            ('Какие данные обрабатываются', '<ul><li><b>Аккаунт:</b> адрес электронной почты.</li><li><b>Данные команды</b>, которые вносят тренер или ассистент: название и логотип; имена игроков, номера, позиции, телефоны, даты рождения и вступления; расписание, посещаемость и составы; результаты и статистика матчей; услуги, начисления, оплаты и долги; настройки команды. Необязательные поля заполняются по желанию.</li><li><b>Ответы игроков</b> «Буду / Не смогу».</li><li><b>Технические журналы сервера:</b> IP-адрес, время и тип запроса — для защиты от злоупотреблений и поиска ошибок.</li></ul>'),
            ('Где хранятся данные', '<p>На сервере в дата-центре в Алматы (Казахстан). Резервные копии сервера хранятся на том же сервере, а также у разработчика в Казахстане. Зашифрованные резервные копии также могут храниться у наших технических подрядчиков, в том числе за пределами Казахстана.</p>'),
            ('Письма с кодом входа', '<p>Письмо с кодом входа отправляется через почтовый сервис Google (Gmail). Чтобы доставить письмо, Google обрабатывает адрес получателя и текст письма с кодом по своим правилам; других данных в открытом виде Google не получает. Запрашивая код, вы соглашаетесь на такую отправку.</p>'),
            ('Кто что видит', '<ul><li><b>Тренер-владелец и ассистенты</b> — все данные своей команды.</li><li><b>Игрок</b> — только свою страницу: свои данные, расписание и то, что разрешил тренер (состав, звенья, статистика команды, ответы других игроков, свои оплаты). Телефоны, даты рождения и финансы других игроков игрок не видит.</li><li><b>Разработчик</b> как администратор сервера технически имеет доступ к данным и использует его только для работы сервиса и для поддержки по вашему запросу.</li></ul>'),
            ('Зачем нужны данные', '<p>Только для работы приложения: вход, синхронизация, страница игрока и поддержка. Данные не продаются, не передаются третьим лицам и не используются для рекламы. В приложении нет рекламы, систем аналитики и сторонних SDK, которые собирали бы данные. TeamWing не обрабатывает банковские платежи: учёт оплат — это записи, которые делает тренер.</p>'),
            ('Разрешения', '<ul><li><b>Фото</b> — только чтобы вы сами выбрали изображение для логотипа команды. Остальная фототека приложению не передаётся.</li><li><b>Файлы</b> — только тот файл резервной копии, который вы сами выбрали для восстановления.</li></ul><p>Камера, микрофон и геолокация не используются.</p>'),
            ('Резервные копии на телефоне', '<p>Копия создаётся только по вашей команде и сохраняется туда, куда вы выберете в меню «Поделиться», — например, в iCloud Drive. Копия — это JSON-файл <b>без пароля и шифрования</b>, в нём есть телефоны, даты рождения и финансовая история команды. Храните его у себя и не передавайте посторонним. Если вы сохраните копию в iCloud Drive или другой сервис, она хранится по правилам этого сервиса.</p><p>Перед восстановлением из копии приложение автоматически сохраняет текущие данные на телефоне, чтобы их можно было вернуть.</p>'),
            ('Данные игроков', '<p>TeamWing — инструмент тренера. Внося сведения об игроках, тренер отвечает за то, чтобы игроки знали, какие данные он ведёт, а за несовершеннолетних — их родители или законные представители. Аккаунт игрока младше 18 лет создаётся с согласия родителя или законного представителя. Исправить свои данные игрок может через тренера. TeamWing не создаёт публичных профилей и ничего не публикует.</p>'),
            ('Сроки хранения', '<p>Данные аккаунта и команды хранятся, пока существует аккаунт. Журналы сервера и резервные копии сервера — не дольше 7 дней, зашифрованные резервные копии у технических подрядчиков — не дольше 60 дней.</p>'),
            ('Удаление аккаунта и данных', '<ul><li><b>В приложении:</b> «Настройки» → «Аккаунт» → «Удалить аккаунт» (у игрока — на вкладке «Я»). Если удаляет тренер-владелец, команда и все её данные удаляются с сервера, а копия на его телефоне остаётся. Если ассистент или игрок — он выходит из команды, его ответы и аккаунт удаляются.</li><li><b>Письмом</b> на <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> с адреса аккаунта — удалим в течение 30 дней.</li><li>Из резервных копий сервера данные исчезают не позже чем через 7 дней, из зашифрованных резервных копий у подрядчиков — не позже чем через 60 дней.</li><li>Данные на телефоне удаляются вместе с приложением; файлы-копии, которые вы сохранили сами, удалите вручную.</li></ul><p>Подробнее — на странице <a href="/teamwing-site/delete-account.html">«Удаление аккаунта»</a>.</p>'),
            ('Безопасность', '<p>Соединение с сервером — только по HTTPS. Доступ к серверу — только по ключу, вход в панель администратора — с двухфакторной защитой. Вход в приложение хранится в защищённом хранилище телефона.</p>'),
            ('Тестирование через TestFlight', '<p>Если вы тестируете бету, Apple может передавать разработчику отчёты о сбоях и ваши отзывы с той информацией, которую вы сами в них укажете. Подробнее — в <a href="https://www.apple.com/legal/privacy/data/en/test-flight/">правилах TestFlight</a>. Не прикладывайте к отзывам скриншоты с реальными данными игроков без необходимости.</p>'),
            ('Изменения', '<p>Если политика изменится, новая версия появится на этой странице с новой датой. О существенных изменениях мы сообщим в приложении.</p>'),
            ('Связь', '<p>Владелец приложения: Yevgeniy Avdonin.<br>Вопросы о конфиденциальности: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
        ],
        'support_title': 'Поддержка',
        'support_lead': 'Ответы на частые вопросы. Не нашли свой — напишите, ответим.',
        'faq': [
            ('Как установить бету?', '<ol><li>Установите приложение <b>TestFlight</b> из App Store.</li><li>Откройте на iPhone приглашение — письмо или ссылку — и нажмите «Принять», затем «Установить».</li><li>Обновления приходят через TestFlight.</li></ol>'),
            ('Где хранятся данные команды?', '<p>Без аккаунта — только на вашем iPhone, внутри приложения, поэтому регулярно делайте резервные копии. Если тренер входит в аккаунт (с версии 0.2), данные команды хранятся ещё и на сервере TeamWing в Казахстане. Подробнее — в <a href="/teamwing-site/privacy.html">политике конфиденциальности</a>.</p>'),
            ('Как сохранить копию в iCloud?', '<ol><li>«Настройки» → «Резервная копия и восстановление» → сохранить данные.</li><li>В меню выберите «Сохранить в Файлы» → iCloud Drive → папку (например, TeamWing) → «Сохранить».</li><li>Откройте «Файлы» и убедитесь, что копия появилась и загрузилась.</li></ol>'),
            ('Как перенести команду на другой телефон?', '<ol><li>На старом телефоне сохраните копию в iCloud Drive или отправьте файл себе.</li><li>На новом установите TeamWing, откройте «Настройки» → «Резервная копия и восстановление» → «Выбрать файл копии».</li><li>Проверьте содержимое копии и подтвердите замену.</li></ol>'),
            ('Я перешёл с Expo Go — где мои данные?', '<p>Версия из TestFlight — отдельное приложение, данные из Expo Go в неё сами не переносятся. Сохраните копию в Expo Go и восстановите её в TeamWing, как описано выше. Не удаляйте Expo Go, пока не убедитесь, что всё перенеслось.</p>'),
            ('Можно посмотреть приложение без своих данных?', '<p>Да: при первом запуске нажмите «Пройти обучение на примере» — приложение покажет вымышленную хоккейную команду с подсказками по шагам. Ваши данные не затрагиваются. Пройти обучение заново: «Настройки» → «Пройти обучение заново».</p>'),
            ('Могут ли игроки видеть свои данные?', '<p>Да, с версии 0.2. Тренер приглашает игрока кодом, игрок входит по почте, видит своё расписание и отвечает «Буду / Не смогу». Состав, звенья, статистику и свои оплаты игрок видит, если это разрешил тренер.</p>'),
            ('Как удалить аккаунт?', '<p>«Настройки» → «Аккаунт» → «Удалить аккаунт» (у игрока — вкладка «Я»). Подробнее — на странице <a href="/teamwing-site/delete-account.html">«Удаление аккаунта»</a>.</p>'),
        ],
        'contact_h': 'Написать нам',
        'contact': f'Почта: <a href="mailto:{EMAIL}">{EMAIL}</a>. Если вы тестируете бету, можно отправить отзыв прямо из TestFlight — сделайте скриншот в приложении и нажмите «Поделиться бета-отзывом».',
    },
    'en': {
        'title': 'TeamWing — a coach’s app for amateur teams',
        'desc': 'An iPhone app for amateur team coaches: roster, schedule, attendance, payments and match stats. Data stays on your phone or on a server in Kazakhstan.',
        'h1': 'Your whole team in one phone',
        'lead': 'Roster, practices, attendance, fees and match stats. No spreadsheets, notebooks or recounting in group chats.',
        'badge': 'Join the beta',
        'badge_small': 'TestFlight · for iPhone',
        'soon': 'TestFlight beta — by invitation',
        'note': 'For iPhone. The interface is in English and Russian.',
        'feat_h': 'What TeamWing does',
        'feat': [
            ('users', 'Players and lineups', 'Player cards with numbers and positions, lines and lineup variants — drag and drop.'),
            ('cal', 'Schedule', 'Weekly practices, with single sessions rescheduled or cancelled.'),
            ('check', 'Attendance', 'Mark it in a couple of taps and see who shows up and who skips.'),
            ('coin', 'Fees and debts', 'Services and memberships, monthly charges, full and partial payments, team fund and treasurer.'),
            ('trophy', 'Games and stats', 'Friendly game results, goals, assists, penalties and goalies.'),
            ('cloud', 'Backups', 'The whole team in one file — save it to iCloud Drive and restore on another phone.'),
        ],
        'priv_h': 'Team data, protected',
        'priv': 'No ads or analytics. Without an account, the database lives only on the coach’s phone. An account lets you bring in assistants and players — then data is stored on a server in Kazakhstan.',
        'why_h': 'Why TeamWing',
        'why': 'Made in Almaty by a developer with almost 20 years in financial systems, for an amateur team he knows. The goal is simple: a coach shouldn’t have to keep the team in their head and in five different chats.',
        'nav_privacy': 'Privacy',
        'nav_support': 'Support',
        'nav_delete': 'Account deletion',
        'delete_title': 'Account deletion',
        'delete_lead': 'How to delete your TeamWing account and the data linked to it.',
        'delete': [
            ('In the app', '<ol><li>Open TeamWing and sign in.</li><li>Coach or assistant: Settings → Account → Delete account. Player: the “Me” tab → Delete account.</li><li>Confirm the deletion.</li></ol>'),
            ('Without the app', '<p>Email <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> from the address linked to your account, with the subject “Account deletion”. We will delete the account and its data within 30 days and reply to your email.</p>'),
            ('What is deleted', '<ul><li>Your account and email address.</li><li>If you are the owning coach — the team and all its data on the server: players, schedule, attendance, games, finances, players’ replies. Assistants and players lose access to the team.</li><li>If you are an assistant or a player — your team membership and your “Going / Can’t make it” replies.</li></ul>'),
            ('What remains', '<ul><li>Server backups and logs — for no longer than 7 days, encrypted backups held by technical contractors — for no longer than 60 days; then deleted automatically.</li><li>Data on your phone — until you delete the app. The owning coach’s copy of the team stays on their phone and works without the server.</li><li>Details about a player that the coach entered into their team (name, number, phone, etc.) are the coach’s team data. To have them deleted, contact the coach or write to us.</li></ul>'),
        ],
        'nav_home': 'Home',
        'made': 'Made in Almaty',
        'privacy_title': 'Privacy Policy',
        'updated': 'Updated',
        'privacy': [
            ('', '<p class="hi"><b>In short:</b> you can use TeamWing without an account — then everything you enter stays only on your phone. If a coach signs in, the team’s data is also stored on the TeamWing server in Kazakhstan (Almaty), so the coach, assistants and players all see the same thing. No ads, no analytics, no selling of data.</p>'),
            ('Who is responsible', '<p>App owner and server operator: Yevgeniy Avdonin, Almaty, Kazakhstan. Contact: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
            ('Two ways to use the app', '<p><b>Without an account.</b> Everything the coach enters is stored in a file inside the app on the phone. The app does not contact a server, and the developer has no access to this data.</p><p><b>With an account.</b> Team data is stored on the phone and on the TeamWing server. The server keeps the coach’s and assistants’ devices in sync and lets players see their schedule and reply “Going / Can’t make it”. Sign-in uses a code sent by email; no password is needed.</p>'),
            ('What data is processed', '<ul><li><b>Account:</b> email address.</li><li><b>Team data</b> entered by the coach or an assistant: team name and logo; player names, numbers, positions, phone numbers, dates of birth and joining; schedule, attendance and lineups; game results and stats; services, charges, payments and debts; team settings. Optional fields are filled in only if you choose to.</li><li><b>Players’ replies</b> “Going / Can’t make it”.</li><li><b>Server logs:</b> IP address, time and type of request — to prevent abuse and find errors.</li></ul>'),
            ('Where data is stored', '<p>On a server in a data centre in Almaty, Kazakhstan. Server backups are kept on the same server and by the developer in Kazakhstan. Encrypted backups may also be kept by our technical contractors, including outside Kazakhstan.</p>'),
            ('Sign-in code emails', '<p>Emails with a sign-in code are sent through Google’s email service (Gmail). To deliver them, Google processes the recipient’s address and the email with the code under its own terms; Google receives no other data in readable form. By requesting a code you agree to this.</p>'),
            ('Who sees what', '<ul><li><b>The owning coach and assistants</b> — all of their team’s data.</li><li><b>A player</b> — only their own page: their own details, the schedule and whatever the coach allows (roster, lines, team stats, other players’ replies, their own payments). A player never sees other players’ phone numbers, dates of birth or finances.</li><li><b>The developer</b>, as the server administrator, technically has access to the data and uses it only to run the service and to help when you ask for support.</li></ul>'),
            ('Why data is used', '<p>Only to make the app work: sign-in, sync, the player page and support. Data is not sold, not shared with third parties and not used for advertising. The app has no ads, no analytics and no third-party SDKs that collect data. TeamWing does not process bank payments: payment tracking is records the coach makes.</p>'),
            ('Permissions', '<ul><li><b>Photos</b> — only so you can pick an image for the team logo yourself. The rest of your library is not shared with the app.</li><li><b>Files</b> — only the backup file you choose to restore.</li></ul><p>The camera, microphone and location are not used.</p>'),
            ('Backups on the phone', '<p>A backup is created only when you ask and saved wherever you choose in the Share menu — for example, iCloud Drive. A backup is a JSON file <b>without a password or encryption</b>; it contains the team’s phone numbers, dates of birth and payment history. Keep it to yourself and do not share it. If you save a backup to iCloud Drive or another service, that service’s terms apply.</p><p>Before restoring from a backup, the app automatically saves the current data on the phone so it can be rolled back.</p>'),
            ('Player data', '<p>TeamWing is a coach’s tool. When entering information about players, the coach is responsible for letting them know what data is kept — and, for minors, their parents or legal guardians. A player account for someone under 18 is created with the consent of a parent or legal guardian. Players can have their details corrected through their coach. TeamWing creates no public profiles and publishes nothing.</p>'),
            ('Retention', '<p>Account and team data are kept while the account exists. Server logs and server backups are kept for no longer than 7 days; encrypted backups held by technical contractors — for no longer than 60 days.</p>'),
            ('Deleting your account and data', '<ul><li><b>In the app:</b> Settings → Account → Delete account (players: the “Me” tab). If the owning coach deletes their account, the team and all its data are deleted from the server, and the copy on their phone remains. If an assistant or a player does, they leave the team and their replies and account are deleted.</li><li><b>By email</b> to <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> from your account’s address — we delete within 30 days.</li><li>Data disappears from server backups within 7 days and from encrypted backups held by contractors within 60 days.</li><li>Data on the phone is removed together with the app; delete backup files you saved yourself manually.</li></ul><p>More on the <a href="/teamwing-site/en/delete-account.html">Account deletion</a> page.</p>'),
            ('Security', '<p>Connections to the server use HTTPS only. Server access is key-only, and the admin panel requires two-factor sign-in. Your app sign-in is kept in the phone’s secure storage.</p>'),
            ('Testing via TestFlight', '<p>If you test the beta, Apple may share crash reports and your feedback, including whatever you put in it, with the developer. See <a href="https://www.apple.com/legal/privacy/data/en/test-flight/">TestFlight &amp; Privacy</a>. Please avoid attaching screenshots with real player data unless needed.</p>'),
            ('Changes', '<p>If this policy changes, the new version will appear on this page with a new date. We will tell you about significant changes in the app.</p>'),
            ('Contact', '<p>App owner: Yevgeniy Avdonin.<br>Privacy questions: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
        ],
        'support_title': 'Support',
        'support_lead': 'Answers to common questions. Didn’t find yours? Write to us.',
        'faq': [
            ('How do I install the beta?', '<ol><li>Install <b>TestFlight</b> from the App Store.</li><li>Open the invitation — email or link — on your iPhone, tap Accept, then Install.</li><li>Updates arrive through TestFlight.</li></ol>'),
            ('Where is the team data stored?', '<p>Without an account — only on your iPhone, inside the app, so make backups regularly. If a coach signs in (from version 0.2), the team’s data is also stored on the TeamWing server in Kazakhstan. See the <a href="/teamwing-site/en/privacy.html">privacy policy</a>.</p>'),
            ('How do I save a backup to iCloud?', '<ol><li>Settings («Настройки») → Backup and restore («Резервная копия и восстановление») → save data.</li><li>In the menu choose Save to Files → iCloud Drive → a folder (e.g. TeamWing) → Save.</li><li>Open Files and check that the backup is there and uploaded.</li></ol>'),
            ('How do I move the team to another phone?', '<ol><li>On the old phone, save a backup to iCloud Drive or send the file to yourself.</li><li>On the new phone, install TeamWing and open Settings → Backup and restore → Choose backup file («Выбрать файл копии»).</li><li>Review the backup contents and confirm the replacement.</li></ol>'),
            ('Can I try the app without my own data?', '<p>Yes: on first launch tap Take the tutorial — the app shows a fictional hockey team with step-by-step hints. Your data is not touched. To take it again: Settings → Take the tutorial again.</p>'),
            ('Can players see their own data?', '<p>Yes, from version 0.2. The coach invites a player with a code; the player signs in by email, sees their schedule and replies “Going / Can’t make it”. The roster, lines, stats and their own payments are visible if the coach allows it.</p>'),
            ('How do I delete my account?', '<p>Settings → Account → Delete account (players: the “Me” tab). See the <a href="/teamwing-site/en/delete-account.html">Account deletion</a> page.</p>'),
        ],
        'contact_h': 'Contact us',
        'contact': f'Email: <a href="mailto:{EMAIL}">{EMAIL}</a>. If you are testing the beta, you can send feedback right from TestFlight — take a screenshot in the app and tap Share Beta Feedback.',
    },
    'kk': {
        'title': 'TeamWing — әуесқой команда жаттықтырушысының кабинеті',
        'desc': 'Әуесқой команда жаттықтырушысына арналған iPhone қосымшасы: құрам, кесте, қатысу, төлемдер және матч статистикасы. Деректер телефонда немесе Қазақстандағы серверде сақталады.',
        'h1': 'Бүкіл команда — бір телефонда',
        'lead': 'Құрам, жаттығулар, қатысу, жарналар және матч статистикасы. Кестелерсіз, дәптерсіз және чатта қайта санаусыз.',
        'badge': 'Тестер болу',
        'badge_small': 'TestFlight бетасы · iPhone үшін',
        'soon': 'TestFlight бетасы — шақыру бойынша',
        'note': 'iPhone үшін. Интерфейс — орыс және ағылшын тілдерінде.',
        'feat_h': 'TeamWing не істей алады',
        'feat': [
            ('users', 'Ойыншылар мен құрамдар', 'Нөмірі мен позициясы бар ойыншы карталары, буындар мен құрам нұсқалары — сүйреп апару арқылы.'),
            ('cal', 'Кесте', 'Апта күндері бойынша жаттығулар, жекелеген сабақтарды ауыстыру және болдырмау.'),
            ('check', 'Қатысу', 'Бірнеше түртумен белгілеу — кім келеді, кім қалдырады, бәрі көрінеді.'),
            ('coin', 'Жарналар мен қарыздар', 'Қызметтер мен абонементтер, айлық есептеулер, толық және ішінара төлемдер, қор және қазынашы.'),
            ('trophy', 'Матчтар мен статистика', 'Жолдастық ойындар нәтижелері, голдар, пастар, айыппұлдар және қақпашылар.'),
            ('cloud', 'Сақтық көшірмелер', 'Бүкіл команда бір файлда — iCloud Drive-қа сақтап, басқа телефонда қалпына келтіріңіз.'),
        ],
        'priv_h': 'Команда деректері қорғалған',
        'priv': 'Жарнамасыз және аналитикасыз. Аккаунтсыз деректер базасы тек жаттықтырушының телефонында. Аккаунт ассистенттер мен ойыншыларды қосу үшін қажет — сонда деректер Қазақстандағы серверде сақталады.',
        'why_h': 'Неліктен TeamWing',
        'why': 'Қосымшаны Алматыда 20 жылға жуық қаржы жүйелерімен айналысатын әзірлеуші таныс әуесқой команда үшін жасады. Мақсат қарапайым: жаттықтырушы команданы басында және бес түрлі чатта ұстамауы керек.',
        'nav_privacy': 'Құпиялылық',
        'nav_support': 'Қолдау',
        'nav_delete': 'Аккаунтты жою',
        'delete_title': 'Аккаунтты жою',
        'delete_lead': 'TeamWing аккаунтын және оған байланысты деректерді қалай жоюға болады.',
        'delete': [
            ('Қосымша арқылы', '<ol><li>TeamWing-ті ашып, аккаунтқа кіріңіз.</li><li>Жаттықтырушы немесе ассистент: «Настройки» → «Аккаунт» → «Удалить аккаунт». Ойыншы: «Я» қойындысы → «Удалить аккаунт».</li><li>Жоюды растаңыз.</li></ol>'),
            ('Қосымшасыз', '<p>Аккаунт байланған мекенжайдан <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> поштасына «Аккаунтты жою» тақырыбымен жазыңыз. Аккаунт пен деректерді 30 күн ішінде жойып, хатқа жауап береміз.</p>'),
            ('Не жойылады', '<ul><li>Аккаунт және пошта мекенжайы.</li><li>Егер сіз иесі-жаттықтырушы болсаңыз — сервердегі команда және оның барлық деректері: ойыншылар, кесте, қатысу, матчтар, қаржы, ойыншылардың жауаптары. Ассистенттер мен ойыншылар командаға қолжетімділікті жоғалтады.</li><li>Егер сіз ассистент немесе ойыншы болсаңыз — командадағы қатысуыңыз және «Барамын / Бара алмаймын» жауаптарыңыз.</li></ul>'),
            ('Не қалады', '<ul><li>Сервердің сақтық көшірмелері мен журналдары — 7 күннен аспайды, техникалық мердігерлердегі шифрланған сақтық көшірмелер — 60 күннен аспайды; содан кейін автоматты түрде жойылады.</li><li>Телефоныңыздағы деректер — қосымшаны жойғанға дейін. Иесі-жаттықтырушының команда көшірмесі оның телефонында қалады және серверсіз жұмыс істейді.</li><li>Жаттықтырушы өз командасына енгізген ойыншы туралы мәліметтер (аты, нөмірі, телефоны және т.б.) — жаттықтырушының команда деректері. Оларды жою үшін жаттықтырушыға жүгініңіз немесе бізге жазыңыз.</li></ul>'),
        ],
        'nav_home': 'Басты бет',
        'made': 'Алматыда жасалған',
        'privacy_title': 'Құпиялылық саясаты',
        'updated': 'Жаңартылды',
        'privacy': [
            ('', '<p class="hi"><b>Қысқаша:</b> TeamWing-ті аккаунтсыз пайдалануға болады — онда енгізгеніңіздің бәрі тек телефоныңызда сақталады. Жаттықтырушы аккаунтқа кірсе, команда деректері TeamWing-тің Қазақстандағы (Алматы) серверінде де сақталады — жаттықтырушы, ассистенттер мен ойыншылар бірдей ақпаратты көруі үшін. Жарнама, аналитика және деректерді сату жоқ.</p>'),
            ('Деректерге кім жауапты', '<p>Қосымша иесі және сервер операторы — Yevgeniy Avdonin, Алматы, Қазақстан. Байланыс: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
            ('Жұмыстың екі режимі', '<p><b>Аккаунтсыз.</b> Жаттықтырушы енгізгеннің бәрі телефондағы қосымшаның ішіндегі файлда сақталады. Қосымша серверге жүгінбейді, әзірлеушінің бұл деректерге қолжетімділігі жоқ.</p><p><b>Аккаунтпен.</b> Команда деректері телефонда және TeamWing серверінде сақталады. Сервер жаттықтырушы мен ассистенттердің құрылғыларын синхрондау үшін, ал ойыншылар өз кестесін көріп, «Барамын / Бара алмаймын» деп жауап беруі үшін қажет. Кіру — поштаға келетін код арқылы; құпиясөз қажет емес.</p>'),
            ('Қандай деректер өңделеді', '<ul><li><b>Аккаунт:</b> электрондық пошта мекенжайы.</li><li><b>Команда деректері</b>, оларды жаттықтырушы немесе ассистент енгізеді: команда атауы мен логотипі; ойыншылардың аты-жөні, нөмірлері, позициялары, телефондары, туған және қосылған күндері; кесте, қатысу және құрамдар; матч нәтижелері мен статистикасы; қызметтер, есептеулер, төлемдер мен қарыздар; команда баптаулары. Міндетті емес өрістер қалауыңыз бойынша толтырылады.</li><li><b>Ойыншылардың жауаптары</b> «Барамын / Бара алмаймын».</li><li><b>Сервердің техникалық журналдары:</b> IP-мекенжай, сұраныстың уақыты мен түрі — теріс пайдаланудан қорғау және қателерді табу үшін.</li></ul>'),
            ('Деректер қайда сақталады', '<p>Алматыдағы (Қазақстан) деректер орталығындағы серверде. Сервердің сақтық көшірмелері сол серверде және Қазақстандағы әзірлеушіде сақталады. Шифрланған сақтық көшірмелер біздің техникалық мердігерлерімізде, соның ішінде Қазақстаннан тыс жерде де сақталуы мүмкін.</p>'),
            ('Кіру коды бар хаттар', '<p>Кіру коды бар хат Google пошта сервисі (Gmail) арқылы жіберіледі. Хатты жеткізу үшін Google алушының мекенжайы мен коды бар хатты өз ережелері бойынша өңдейді; Google басқа деректерді ашық түрде алмайды. Кодты сұрау арқылы сіз осындай жіберуге келісесіз.</p>'),
            ('Кім нені көреді', '<ul><li><b>Иесі-жаттықтырушы мен ассистенттер</b> — өз командасының барлық деректерін.</li><li><b>Ойыншы</b> — тек өз бетін: өз деректерін, кестені және жаттықтырушы рұқсат еткенді (құрам, буындар, команда статистикасы, басқа ойыншылардың жауаптары, өз төлемдері). Ойыншы басқа ойыншылардың телефондарын, туған күндерін және қаржысын көрмейді.</li><li><b>Әзірлеуші</b> сервер әкімшісі ретінде деректерге техникалық қолжетімділікке ие және оны тек сервистің жұмысы үшін және сіздің сұрауыңыз бойынша қолдау үшін пайдаланады.</li></ul>'),
            ('Деректер не үшін қажет', '<p>Тек қосымшаның жұмысы үшін: кіру, синхрондау, ойыншы беті және қолдау. Деректер сатылмайды, үшінші тараптарға берілмейді және жарнама үшін пайдаланылмайды. Қосымшада жарнама, аналитика жүйелері және деректер жинайтын үшінші тарап SDK-лары жоқ. TeamWing банк төлемдерін өңдемейді: төлемдер есебі — жаттықтырушы жасайтын жазбалар.</p>'),
            ('Рұқсаттар', '<ul><li><b>Фото</b> — тек команда логотипіне сурет таңдауыңыз үшін. Фототекаңыздың қалған бөлігі қосымшаға берілмейді.</li><li><b>Файлдар</b> — тек қалпына келтіру үшін өзіңіз таңдаған сақтық көшірме файлы.</li></ul><p>Камера, микрофон және геолокация пайдаланылмайды.</p>'),
            ('Телефондағы сақтық көшірмелер', '<p>Көшірме тек сіздің командаңыз бойынша жасалады және «Бөлісу» мәзірінде таңдаған жерге сақталады — мысалы, iCloud Drive-қа. Көшірме — <b>құпиясөзсіз және шифрлаусыз</b> JSON файлы, онда команданың телефондары, туған күндері және қаржы тарихы бар. Оны өзіңізде сақтаңыз және бөгде адамдарға бермеңіз. Көшірмені iCloud Drive-қа немесе басқа сервиске сақтасаңыз, сол сервистің ережелері қолданылады.</p><p>Көшірмеден қалпына келтірер алдында қосымша ағымдағы деректерді қайтару мүмкін болуы үшін телефонда автоматты түрде сақтайды.</p>'),
            ('Ойыншылардың деректері', '<p>TeamWing — жаттықтырушының құралы. Ойыншылар туралы мәліметтерді енгізгенде жаттықтырушы олардың қандай деректер жүргізілетінін білуіне, ал кәмелетке толмағандар үшін — олардың ата-аналарының немесе заңды өкілдерінің білуіне жауапты. 18 жасқа толмаған ойыншының аккаунты ата-анасының немесе заңды өкілінің келісімімен жасалады. Ойыншы өз деректерін жаттықтырушы арқылы түзете алады. TeamWing жария профильдер жасамайды және ештеңе жарияламайды.</p>'),
            ('Сақтау мерзімдері', '<p>Аккаунт пен команда деректері аккаунт бар болғанша сақталады. Сервер журналдары мен сервердің сақтық көшірмелері — 7 күннен аспайды, техникалық мердігерлердегі шифрланған сақтық көшірмелер — 60 күннен аспайды.</p>'),
            ('Аккаунт пен деректерді жою', '<ul><li><b>Қосымшада:</b> «Настройки» → «Аккаунт» → «Удалить аккаунт» (ойыншыда — «Я» қойындысында). Иесі-жаттықтырушы жойса, команда және оның барлық деректері серверден жойылады, ал оның телефонындағы көшірме қалады. Ассистент немесе ойыншы жойса — ол командадан шығады, оның жауаптары мен аккаунты жойылады.</li><li><b>Хат арқылы</b> <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a> мекенжайына аккаунт поштасынан — 30 күн ішінде жоямыз.</li><li>Сервердің сақтық көшірмелерінен деректер 7 күннен, мердігерлердегі шифрланған сақтық көшірмелерден 60 күннен кешіктірмей жойылады.</li><li>Телефондағы деректер қосымшамен бірге жойылады; өзіңіз сақтаған көшірме файлдарын қолмен жойыңыз.</li></ul><p>Толығырақ — <a href="/teamwing-site/kk/delete-account.html">«Аккаунтты жою»</a> бетінде.</p>'),
            ('Қауіпсіздік', '<p>Серверге қосылу — тек HTTPS арқылы. Серверге қолжетімділік — тек кілт арқылы, әкімші панеліне кіру — екі факторлы қорғаумен. Қосымшаға кіру телефонның қорғалған қоймасында сақталады.</p>'),
            ('TestFlight арқылы тестілеу', '<p>Бетаны тестілесеңіз, Apple әзірлеушіге ақаулар туралы есептерді және сіз көрсеткен ақпараты бар пікірлеріңізді бере алады. Толығырақ — <a href="https://www.apple.com/legal/privacy/data/en/test-flight/">TestFlight ережелерінде</a>. Қажет болмаса, пікірлерге ойыншылардың нақты деректері бар скриншоттарды тіркемеңіз.</p>'),
            ('Өзгерістер', '<p>Саясат өзгерсе, жаңа нұсқа осы бетте жаңа күнмен жарияланады. Елеулі өзгерістер туралы қосымшада хабарлаймыз.</p>'),
            ('Байланыс', '<p>Қосымша иесі: Yevgeniy Avdonin.<br>Құпиялылық сұрақтары: <a href="mailto:teamwing.app@gmail.com">teamwing.app@gmail.com</a></p>'),
        ],
        'support_title': 'Қолдау',
        'support_lead': 'Жиі қойылатын сұрақтарға жауаптар. Өз сұрағыңызды таппасаңыз — жазыңыз.',
        'faq': [
            ('Бетаны қалай орнатамын?', '<ol><li>App Store-дан <b>TestFlight</b> қосымшасын орнатыңыз.</li><li>iPhone-да шақыруды — хатты немесе сілтемені — ашып, «Қабылдау», сосын «Орнату» басыңыз.</li><li>Жаңартулар TestFlight арқылы келеді.</li></ol>'),
            ('Команда деректері қайда сақталады?', '<p>Аккаунтсыз — тек iPhone-ыңызда, қосымшаның ішінде, сондықтан сақтық көшірмелерді жүйелі түрде жасаңыз. Жаттықтырушы аккаунтқа кірсе (0.2 нұсқасынан бастап), команда деректері TeamWing-тің Қазақстандағы серверінде де сақталады. Толығырақ — <a href="/teamwing-site/kk/privacy.html">құпиялылық саясатында</a>.</p>'),
            ('Көшірмені iCloud-қа қалай сақтаймын?', '<ol><li>«Настройки» → «Резервная копия и восстановление» → деректерді сақтау.</li><li>Мәзірден «Файлдарға сақтау» → iCloud Drive → қалта (мысалы, TeamWing) → «Сақтау» таңдаңыз.</li><li>«Файлдар» қосымшасын ашып, көшірменің пайда болып, жүктелгенін тексеріңіз.</li></ol>'),
            ('Команданы басқа телефонға қалай көшіремін?', '<ol><li>Ескі телефонда көшірмені iCloud Drive-қа сақтаңыз немесе файлды өзіңізге жіберіңіз.</li><li>Жаңасында TeamWing орнатып, «Настройки» → «Резервная копия и восстановление» → «Выбрать файл копии» ашыңыз.</li><li>Көшірме мазмұнын тексеріп, ауыстыруды растаңыз.</li></ol>'),
            ('Қосымшаны өз деректерімсіз көруге бола ма?', '<p>Иә: алғаш іске қосқанда «Пройти обучение на примере» түймесін басыңыз — қосымша ойдан шығарылған хоккей командасын қадамдық кеңестермен көрсетеді. Деректеріңізге әсер етпейді. Қайта өту: «Настройки» → «Пройти обучение заново».</p>'),
            ('Ойыншылар өз деректерін көре ала ма?', '<p>Иә, 0.2 нұсқасынан бастап. Жаттықтырушы ойыншыны кодпен шақырады, ойыншы пошта арқылы кіріп, өз кестесін көреді және «Барамын / Бара алмаймын» деп жауап береді. Құрамды, буындарды, статистиканы және өз төлемдерін жаттықтырушы рұқсат етсе көреді.</p>'),
            ('Аккаунтты қалай жоямын?', '<p>«Настройки» → «Аккаунт» → «Удалить аккаунт» (ойыншыда — «Я» қойындысы). Толығырақ — <a href="/teamwing-site/kk/delete-account.html">«Аккаунтты жою»</a> бетінде.</p>'),
        ],
        'contact_h': 'Бізге жазу',
        'contact': f'Пошта: <a href="mailto:{EMAIL}">{EMAIL}</a>. Бетаны тестілеп жүрсеңіз, пікірді TestFlight-тан тікелей жібере аласыз — қосымшада скриншот жасап, «Бета пікірімен бөлісу» түймесін басыңыз.',
    },
}


def url(lang, page):
    prefix = BASE if lang == 'ru' else f'{BASE}{lang}/'
    return prefix + ('' if page == 'index' else f'{page}.html')


def page(lang, name, title, desc, body):
    t = T[lang]
    langs = ''.join(
        f'<a href="{url(l, name)}" class="{"on" if l == lang else ""}" hreflang="{l}">{LANG_LABEL[l]}</a>' for l in LANGS
    )
    alternates = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://warlockjohn.github.io{url(l, name)}">' for l in LANGS)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://warlockjohn.github.io{BASE}assets/icon.png">
<meta name="theme-color" content="#F2F4FA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1222" media="(prefers-color-scheme: dark)">
{alternates}
<link rel="icon" href="{BASE}assets/favicon.png">
<link rel="apple-touch-icon" href="{BASE}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{BASE}style.css">
</head>
<body>
<div class="wrap">
<header class="top">
  <a class="brand" href="{url(lang, 'index')}"><img src="{BASE}assets/icon.png" alt="">TeamWing</a>
  <nav class="langs">{langs}</nav>
</header>
{body}
<footer>
  <span>© 2026 TeamWing · {t['made']}</span>
  <a href="{url(lang, 'index')}">{t['nav_home']}</a>
  <a href="{url(lang, 'privacy')}">{t['nav_privacy']}</a>
  <a href="{url(lang, 'support')}">{t['nav_support']}</a>
  <a href="{url(lang, 'delete-account')}">{t['nav_delete']}</a>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
</footer>
</div>
</body>
</html>
'''


def home(lang):
    t = T[lang]
    feat = ''.join(
        f'<div class="card"><div class="ico">{ICONS[i]}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t['feat']
    )
    cta = (f'<a class="badge" href="{BETA}"><span><small>{t["badge_small"]}</small>{t["badge"]}</span></a>'
           if BETA else f'<span class="soon">{t["soon"]}</span>')
    body = f'''<section class="hero">
  <div>
    <h1>{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    {cta}
    <p class="note">{t['note']}</p>
  </div>
  <img class="appicon" src="{BASE}assets/icon.png" alt="TeamWing" width="260">
</section>
<h2>{t['feat_h']}</h2>
<section class="features">{feat}</section>
<section class="why priv"><div class="ico">{ICONS['lock']}</div><div><h2>{t['priv_h']}</h2><p>{t['priv']}</p></div></section>
<section class="why"><h2>{t['why_h']}</h2><p>{t['why']}</p></section>'''
    return page(lang, 'index', t['title'], t['desc'], body)


def privacy(lang):
    t = T[lang]
    parts = ''.join((f'<h2>{h}</h2>' if h else '') + b for h, b in t['privacy'])
    body = f'''<article class="doc">
  <h1>{t['privacy_title']}</h1>
  <p class="date">{t['updated']}: {UPDATED[lang]}</p>
  {parts}
</article>'''
    return page(lang, 'privacy', f"{t['privacy_title']} — TeamWing", t['desc'], body)


def support(lang):
    t = T[lang]
    faq = ''.join(f'<details><summary>{q}</summary>{a}</details>' for q, a in t['faq'])
    body = f'''<article class="doc">
  <h1>{t['support_title']}</h1>
  <p class="date">{t['support_lead']}</p>
  {faq}
</article>
<section class="why contact">
  <img src="{BASE}assets/icon.png" alt="" width="96" style="border-radius:22%">
  <div><h2>{t['contact_h']}</h2><p>{t['contact']}</p></div>
</section>'''
    return page(lang, 'support', f"{t['support_title']} — TeamWing", t['desc'], body)


def delete_account(lang):
    t = T[lang]
    parts = ''.join(f'<h2>{h}</h2>' + b for h, b in t['delete'])
    body = f'''<article class="doc">
  <h1>{t['delete_title']}</h1>
  <p class="date">{t['delete_lead']}</p>
  {parts}
</article>'''
    return page(lang, 'delete-account', f"{t['delete_title']} — TeamWing", t['desc'], body)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for lang in LANGS:
        d = here if lang == 'ru' else os.path.join(here, lang)
        os.makedirs(d, exist_ok=True)
        for name, fn in [('index', home), ('privacy', privacy), ('support', support), ('delete-account', delete_account)]:
            with open(os.path.join(d, f'{name}.html'), 'w', encoding='utf-8') as f:
                f.write(fn(lang))
    print('ok')
