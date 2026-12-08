/* Ask IMR word lists for the languages of IMR's audiences (8 Dec 2026).
   Ask IMR itself only reads English and Indonesian. Before it reads a question, it looks here for
   words and phrases in other languages and adds the English words they stand for, so that
   "कतारमा मेरो तलब तिरिएको छैन" is read like "Qatar salary my" and finds Qatar and Wages.
   Nothing is sent anywhere: the list is loaded once and used in the browser.

   How to read and edit it: each language has groups of [English words, 'word, word, word'].
   - Words in non-Latin scripts (Arabic, Devanagari, Thai, Chinese ...) match anywhere in the
     question, because many of these languages do not put spaces between words or attach
     endings ("कतारमा" = in Qatar). So use words of at least two letters that do not hide inside
     other common words.
   - Latin-script words (Javanese, Tagalog, Vietnamese, Roman Urdu ...) are written without accents
     and match whole words; end one with * to match any word that starts with it.
   - The English words on the left must be ones Ask IMR knows: see TOPIC_WORDS, PHRASES and
     URGENT in ask-imr.js. "help me", "beaten", "locked", "no food", "raped", "arrested" and
     "police" also put the urgent hotline box first.
   Not yet checked by native speakers (like the Clinic's own translations). Corrections welcome. */
window.ASK_IMR_LEX = {
  // Countries, in every language below. Ask IMR knows the English names on the left.
  places: [
    ['malaysia', 'malaysia, ma lai, ma lai xi a, मलेसिया, मलेशिया, ملائیشیا, ملیشیا, ماليزيا, মালয়েশিয়া, মালয়েশিয়া, මැලේසියා, மலேசியா, မလေးရှား, ម៉ាឡេស៊ី, มาเลเซีย, ມາເລເຊຍ, 馬來西亞, 马来西亚, 大馬, 말레이시아, マレーシア'],
    ['singapore', 'singapura, xin ga po, सिंगापुर, सिङ्गापुर, سنگاپور, سنغافورة, সিঙ্গাপুর, සිංගප්පූරුව, சிங்கப்பூர், စင်ကာပူ, សិង្ហបុរី, สิงคโปร์, ສິງກະໂປ, 新加坡, 싱가포르, シンガポール'],
    ['hong kong', 'hongkong, hong cong, हङकङ, हांगकांग, ہانگ کانگ, هونغ كونغ, হংকং, හොංකොං, ஹாங்காங், ဟောင်ကောင်, ហុងកុង, ฮ่องกง, 香港, 홍콩'],
    ['taiwan', 'dai loan, ताइवान, تائیوان, تايوان, তাইওয়ান, තායිවානය, தைவான், ထိုင်ဝမ်, តៃវ៉ាន់, ไต้หวัน, ໄຕ້ຫວັນ, 台灣, 臺灣, 台湾, 대만, 台湾で'],
    ['korea', 'han quoc, kankoku, कोरिया, کوریا, كوريا, কোরিয়া, কোরিয়া, කොරියාව, கொரியா, ကိုရီးယား, កូរ៉េ, เกาหลี, ເກົາຫຼີ, 韓國, 韩国, 한국, 韓国'],
    ['japan', 'nhat ban, sang nhat, o nhat, tai nhat, ben nhat, जापान, جاپان, اليابان, জাপান, ජපානය, ஜப்பான், ဂျပန်, ជប៉ុន, ญี่ปุ่น, ຍີ່ປຸ່ນ, 日本, 일본'],
    ['saudi', 'a rap xe ut, a rap saudi, a rap, saudia, saudiya, uarabuni, साउदी, सऊदी, سعودی, سعودیہ, السعودية, سعودية, الرياض, جدة, مكة, الدمام, عربستان, সৌদি, සෞදි, சவுதி, ဆော်ဒီ, អារ៉ាប៊ីសាអូឌីត, ซาอุ, 沙烏地, 沙特, 사우디, サウジ, ሳውዲ, ሳዑዲ, ሳውድ'],
    ['uae', 'tieu vuong quoc, falme za kiarabu, यूएई, युएई, امارات, الإمارات, الامارات, আমিরাত, එමිරේට්ස්, அமீரகம், ယူအေအီး, អេមីរ៉ាត, สหรัฐอาหรับ, 阿聯酋, 阿联酋, 아랍에미리트, ኢምሬት'],
    ['dubai', 'du bai, दुबई, دبئی, دبی, دبي, দুবাই, ඩුබායි, துபாய், ဒူဘိုင်း, ឌូបៃ, ดูไบ, 杜拜, 迪拜, 두바이, ドバイ, ዱባይ'],
    ['abu dhabi', 'अबु धाबी, ابوظبی, أبوظبي, أبو ظبي, ابوظبي, আবুধাবি'],
    ['qatar', 'ca ta, कतार, क़तर, कतर, قطر, কাতার, කටාර්, கத்தார், ကာတာ, កាតា, กาตาร์, 卡達, 卡塔尔, 카타르, ካታር, ኳታር'],
    ['kuwait', 'co oet, कुवेत, कुवैत, کویت, الكويت, কুয়েত, কুয়েত, කුවේට්, குவைத், ကူဝိတ်, គុយវ៉ែត, คูเวต, 科威特, 쿠웨이트, ኩዌት'],
    ['oman', 'ओमान, عمان, عُمان, مسقط, ওমান, ඕමාන්, ஓமன், ஓமான், อมาน, โอมาน, 阿曼, 오만, ኦማን'],
    ['bahrain', 'बहराइन, बहरीन, بحرین, البحرين, বাহরাইন, බහරේන්, பஹ்ரைன், บาห์เรน, 巴林, 바레인, ባህሬን'],
    ['jordan', 'जोर्डन, जॉर्डन, اردن, الأردن, الاردن, জর্ডান, ජෝර්දාන, ஜோர்டான், จอร์แดน, 約旦, 요르단, ዮርዳኖስ'],
    ['lebanon', 'लेबनान, لبنان, بيروت, লেবানন, ලෙබනන්, லெபனான், เลบานอน, 黎巴嫩, 레바논, ሊባኖስ, ቤይሩት'],
    ['israel', 'इजरायल, इज़राइल, इजराइल, اسرائیل, إسرائيل, ইসরায়েল, ඊශ්‍රායල, இஸ்ரேல், အစ္စရေး, អ៊ីស្រាអែល, อิสราเอล, 以色列, 이스라엘, イスラエル'],
    ['thailand', 'thai lan, थाइल्याण्ड, थाईलैंड, تھائی لینڈ, تايلاند, থাইল্যান্ড, තායිලන්තය, தாய்லாந்து, ထိုင်း, ថៃ, ประเทศไทย, เมืองไทย, ທີ່ໄທ, ຢູ່ໄທ, ໄປໄທ, 泰國, 泰国, 태국, タイで'],
    ['brunei', 'bru nay, ब्रुनाई, برونائی, بروناي, ব্রুনাই, புருனே, ဘရူနိုင်း, ប្រ៊ុយណេ, บรูไน, 汶萊, 文莱, 브루나이'],
    ['indonesia', 'in do ne xi a, इन्डोनेशिया, انڈونیشیا, إندونيسيا, ইন্দোনেশিয়া, இந்தோனேசியா, အင်ဒိုနီးရှား, ឥណ្ឌូនេស៊ី, อินโดนีเซีย, 印尼, 印度尼西亚, 인도네시아, インドネシア'],
    ['philippines', 'phi lip pin, फिलिपिन्स, فلپائن, الفلبين, ফিলিপাইন, பிலிப்பைன்ஸ், ဖိလစ်ပိုင်, ហ្វីលីពីន, ฟิลิปปินส์, 菲律賓, 菲律宾, 필리핀, フィリピン'],
    ['vietnam', 'viet nam, भियतनाम, ویتنام, فيتنام, ভিয়েতনাম, வியட்நாம், ဗီယက်နမ်, វៀតណាម, เวียดนาม, ຫວຽດນາມ, 越南, 베트남, ベトナム'],
    ['nepal', 'nepal, नेपाल, نیپال, نيبال, নেপাল, நேபாளம், 尼泊爾, 尼泊尔, 네팔, ネパール'],
    ['bangladesh', 'बंगलादेश, बांग्लादेश, بنگلہ دیش, بنغلاديش, বাংলাদেশ, பங்களாதேஷ், ဘင်္ဂလားဒေ့ရှ်, 孟加拉, 방글라데시'],
    ['india', 'an do, भारत, इन्डिया, بھارت, ہندوستان, الهند, ভারত, ඉන්දියාව, இந்தியா, အိန္ဒိယ, ឥណ្ឌា, อินเดีย, 印度, 인도'],
    ['pakistan', 'पाकिस्तान, پاکستان, باكستان, পাকিস্তান, பாகிஸ்தான், 巴基斯坦, 파키스탄'],
    ['sri lanka', 'श्रीलंका, سری لنکا, سريلانكا, শ্রীলঙ্কা, ශ්‍රී ලංකා, ලංකාව, இலங்கை, ஸ்ரீலங்கா, 斯里蘭卡, 斯里兰卡'],
    ['myanmar', 'mien dien, म्यानमार, میانمار, ميانمار, মিয়ানমার, மியான்மர், မြန်မာ, មីយ៉ាន់ម៉ា, พม่า, เมียนมา, 緬甸, 缅甸, 미얀마'],
    ['cambodia', 'campuchia, cam pu chia, कम्बोडिया, کمبوڈیا, كمبوديا, কম্বোডিয়া, கம்போடியா, ကမ္ဘောဒီးယား, កម្ពុជា, กัมพูชา, 柬埔寨, 캄보디아'],
    ['laos', 'nuoc lao, ລາວ, ลาว, 寮國, 老挝, 라오스'],
    ['china', 'trung quoc, चीन, چین, الصين, চীন, சீனா, တရုတ်, ចិន, ประเทศจีน, 中國, 中国, 大陸, 대륙, 중국'],
    ['macau', 'ma cao, 澳門, 澳门, 마카오'],
    ['maldives', 'माल्दिभ्स, मालदीव, مالدیپ, المالديف, মালদ্বীপ, මාලදිවයින, மாலத்தீவு'],
    ['cyprus', 'साइप्रस, سائپرس, قبرص, সাইপ্রাস, සයිප්‍රසය, சைப்ரஸ்'],
    ['iran', 'इरान, ایران, إيران'],
    ['turkey', 'tho nhi ky, टर्की, ترکیه, ترکی, تركيا'],
    ['afghanistan', 'افغانستان'],
    ['egypt', 'مصر'],
    ['iraq', 'عراق, العراق'],
    ['ethiopia', 'ኢትዮጵያ'],
    ['romania', 'ru ma ni, रोमानिया'],
    ['poland', 'ba lan, पोल्याण्ड, पोलैंड'],
    ['croatia', 'क्रोएसिया'],
    ['sweden', 'thuy dien, สวีเดน'],
    ['finland', 'phan lan, ฟินแลนด์'],
    ['mexico', 'mexico'],
    ['united states', 'my quoc, estados unidos, अमेरिका, امریکہ, أمريكا, আমেরিকা, 美國, 美国, 미국, アメリカ'],
    ['spain', 'espana'],
    ['brazil', 'brasil'],
    ['canada', 'canada'],
    ['italy', 'italia, इटाली, इटली, اٹلی, إيطاليا, ইতালি']
  ],
  // Words for people of a country count less than a place (see findCountry in ask-imr.js).
  people: [
    ['nepali', 'नेपाली'], ['indonesian', 'orang indonesia, 印尼移工, 印尼籍'], ['filipino', 'pinoy, pinay'], ['vietnamese', 'nguoi viet'],
    ['bangladeshi', 'বাংলাদেশী'], ['sri lankan', 'ලාංකික'], ['burmese', 'မြန်မာလူမျိုး'], ['khmer', 'ខ្មែរ'], ['ethiopian', 'ኢትዮጵያዊ']
  ],
  // Words about suicide or self-harm, in every language: the urgent hotline box comes first.
  urgent: [
    ['suicide', 'bunuh diri, nglalu, magpakamatay, gusto ko nang mamatay, tu tu, muon chet, आत्महत्या, khudkushi, aatmahatya, خودکشی, খুদকুশি, আত্মহত্যা, සියදිවි, தற்கொலை, သတ်သေ, សម្លាប់ខ្លួន, ฆ่าตัวตาย, ຂ້າຕົວຕາຍ, 自殺, 自杀, 想死, 死にたい, 자살, 죽고 싶, انتحار, ራሴን ማጥፋት, kujiua, suicidio, quitarme la vida, me matar']
  ],
  langs: {
    // ---------- Indonesian regional languages ----------
    jv: {name: 'Basa Jawa', words: [
      ['salary', 'gajiku, bayaranku, bayarane, opah, blanjan'], ['unpaid', 'durung dibayar, ora dibayar, dereng dipun bayar, mboten dipun bayar, during dibayar'],
      ['ditahan', 'dipun tahan, dicekel'], ['employer', 'juraganku, bendara, ndara'],
      ['afraid', 'wedi, ajrih'], ['beaten', 'nabok, nggebuki, ngantemi, napuk, digebuki, digebugi, diantemi, dijotos, ditabok, ditapuk, dikaplok, disabet, dipenthung, dipateni'], ['help me', 'tulung, tulungi, tulungana, tulungen, nyuwun tulung'],
      ['no day off', 'ora tau prei, ora ono prei, ora ana prei, mboten wonten prei, ora oleh prei'], ['day off', 'prei, preine'],
      ['go home', 'pengin mulih, wangsul, kondur, bali omah, bali neng omah, mulih kampung'], ['not allowed', 'ora oleh, mboten angsal'],
      ['sick', 'lara, gerah, mriang, ora diobati'], ['fired', 'dilereni, dileren, diusir, dikon lungo'], ['ran away', 'minggat, mlayu'],
      ['locked', 'dikunci neng omah, dikurung, disekap'], ['no food', 'ora diwenehi mangan, ora dipangani, ora oleh mangan, kaliren'],
      ['debt', 'utangan'], ['my', 'aku, kula, kulo, aku iki'], ['work', 'nyambut gawe, kerjo, makarya']]},
    su: {name: 'Basa Sunda', words: [
      ['unpaid', 'teu acan dibayar, can dibayar, teu dibayar, acan dibayar, teu dibere gajih'], ['salary', 'gajih, buruhan, upahna'],
      ['ditahan', 'dicekel, dicekel ku'], ['employer', 'dunungan, juragan, bos abdi'],
      ['beaten', 'digebugan, digebug, ditampiling, dipeupeuh, ditajong, disiksa ku, dicabok'], ['help me', 'tulungan, tulung, nyuhunkeun tulung'],
      ['go home', 'uih, mulih, balik ka lembur, hoyong uih, wangsul'], ['day off', 'pere, libur'], ['sick', 'gering, teu damang, udur'],
      ['fired', 'dipecat, dikaluarkeun, diusir'], ['locked', 'dikonci, dikurung'], ['no food', 'teu dibere tuang, teu dibere dahar, teu dibere kadaharan'],
      ['my', 'abdi, kuring, simkuring, urang']]},
    mad: {name: 'Basa Madura', words: [
      ['salary', 'bajeran, gajina'], ['unpaid', 'ta e bajar, ta ebajar, ghi ta e bajar, gi lom e bajar, tak e bajar'], ['beaten', 'e pokol, epokol, e ghebuk, eghebuk, e tampeleng'],
      ['help me', 'tolong, tolongen'], ['go home', 'mole, terro mole, ngereng mole'], ['sick', 'sakek, songkan'], ['my', 'engkok, sengkok, kaula, bula']]},
    min: {name: 'Baso Minang', words: [
      ['unpaid', 'alun dibayia, alun dibayar, indak dibayia, ndak dibayia, indak dibayar'], ['salary', 'gaji awak, gajih'], ['employer', 'induak samang, toke'],
      ['beaten', 'dipukua, dipukuan, ditampa, ditinju'], ['help me', 'tolonglah, tolong ambo'], ['go home', 'pulang kampuang, babaliak, pulang ka kampuang'],
      ['sick', 'sakik, damam'], ['my', 'ambo, awak, den, aden']]},
    bug: {name: 'Basa Ugi / Mangkasara', words: [
      ['unpaid', 'de pa nabayara, de nabayara, de pa na bayara, tena na bayara, tena nabayara'], ['salary', 'gajiku, gajikku'], ['beaten', 'ripeppe, nappeppe, nipacca, nibambangi'],
      ['help me', 'tulungika, tulungi'], ['go home', 'lisu, lisu ri kampong, ammotere'], ['sick', 'malasa, garring'], ['employer', 'bosku, puangku'], ['my', 'iyya, inakke']]},
    bjn: {name: 'Bahasa Banjar', words: [
      ['unpaid', 'balum dibayar, kada dibayar, kada dibayari, balum dibayari'], ['salary', 'gajih ulun'], ['help me', 'tulungi, tulungi ulun'], ['beaten', 'dipukuli, ditampar, dihantam'],
      ['go home', 'bulik, handak bulik'], ['sick', 'garing, kada nyaman awak'], ['my', 'ulun, unda, aku']]},
    ms: {name: 'Bahasa Melayu', words: [
      ['unpaid', 'tak dibayar, tak bayar, belum bayar, tidak dibayar, tak dapat gaji'], ['passport', 'pasport'], ['employer', 'majikan saya, bos saya, tauke, towkay'],
      ['day off', 'cuti, hari rehat'], ['go home', 'balik kampung, balik negara, pulang negara'], ['beaten', 'kena pukul, dipukul, didera'], ['help me', 'tolong saya']]},
    // ---------- Philippine languages ----------
    tl: {name: 'Tagalog', words: [
      ['union', 'unyon, sumali sa unyon'], ['family', 'pamilya, asawa at anak'], ['discrimination', 'diskriminasyon, dinidiskrimina'], ['housing', 'bodega, tinutulugan, tirahan, kwarto, pinapatulog, matutulugan'], ['fishing', 'seaman, barkong pangisda, mangingisda, pangisda'], ['hospital', 'naospital, ospital'], ['forced labour', 'pinilit magtrabaho, sapilitang trabaho'],
      ['unpaid', 'hindi binabayaran, hindi pa binabayaran, di binabayaran, hindi nagbabayad, walang sahod, hindi pinapasahod, hindi pinasahod, hindi ako binabayaran, delayed ang sahod, hindi ibinigay ang sahod'],
      ['salary', 'sahod ko, suweldo ko, sweldo ko'], ['passport', 'pasaporte ko, kinuha ang pasaporte, hawak ang pasaporte, hawak ng amo'],
      ['beaten', 'sinasaktan, sinaktan, binubugbog, binugbog, sinampal, sinusuntok, sinuntok, ginugulpi, sinisipa, pinapalo, minamaltrato'], ['help me', 'tulong, tulungan, tulungan nyo, saklolo, tulong po'],
      ['no day off', 'walang day off, walang pahinga, walang off, walang rest day, walang day-off'], ['go home', 'umuwi, uuwi, makauwi, pauwiin, gusto ko nang umuwi, uwi na'],
      ['fired', 'tinanggal, sinisante, sinesante, tinerminate, pinaalis'], ['change employer', 'lumipat ng amo, ilipat ng amo, transfer ng amo, palit amo'],
      ['locked', 'nakakulong, ikinulong, kinulong, nakakandado'], ['no food', 'hindi pinapakain, walang pagkain, hindi kumakain, gutom'], ['ran away', 'tumakas, tumakbo, lumayas'],
      ['agency', 'ahensya, ahensiya'], ['debt', 'utang, pautang'], ['sick', 'may sakit, nagkasakit, maysakit'], ['accident', 'naaksidente, aksidente'], ['pregnant', 'buntis'],
      ['police', 'pulis'], ['arrested', 'hinuli, nahuli, inaresto, kinulong ng pulis'], ['maid', 'kasambahay, katulong'], ['raped', 'ginahasa, pinagsamantalahan'],
      ['harassment', 'minolestiya, binastos'], ['complaint', 'reklamo, magreklamo'], ['lawyer', 'abogado'], ['embassy', 'embahada, konsulado'], ['rights', 'karapatan, karapatan ko'],
      ['work', 'trabaho'], ['my', 'ako, ko, akin']]},
    ceb: {name: 'Bisaya / Cebuano', words: [
      ['unpaid', 'wala gibayran, wala pa gibayran, wala ko gibayri, wala gihatag ang sweldo, wala ko swelduhi'], ['beaten', 'gibunalan, gibunal, gikulata, gisumbag, gisagpa, gisakitan'],
      ['help me', 'tabang, tabangi, tabangi ko'], ['go home', 'mopauli, mouli, gusto ko mouli, pauli na'], ['fired', 'gipalagpot, gitangtang, gipahawa'], ['sick', 'nasakit, masakiton'],
      ['locked', 'gisirhan, gi lock'], ['no food', 'wala gipakaon'], ['my', 'ako, akong']]},
    ilo: {name: 'Ilokano', words: [
      ['unpaid', 'saan nga mabayadan, saan a nabayadan, saan nga nabayadan, awan ti sueldo'], ['beaten', 'kinabil, binaut, sinaplit'], ['help me', 'tulongan, tulongandak'],
      ['go home', 'agawid, kayat ko ti agawid'], ['sick', 'agsakit, masakit'], ['my', 'siak, ko']]},
    // ---------- Mainland Southeast Asia ----------
    vi: {name: 'Tiếng Việt', words: [
      ['housing', 'cho o, nha o, ky tuc xa, container'], ['family', 'vo con, dua gia dinh, bao lanh gia dinh'], ['insurance', 'bao hiem'], ['overstay', 'het han visa, qua han visa, het han'], ['covered by labour law', 'luat lao dong bao ve, luat lao dong co bao ve'],
      ['salary', 'luong, tien luong, tien cong'], ['unpaid', 'khong tra luong, chua tra luong, no luong, khong duoc tra, chua duoc tra, khong tra tien, quyt luong'],
      ['passport', 'ho chieu, giu ho chieu'], ['employer', 'chu, ong chu, ba chu, chu nha, chu thue, cong ty'], ['change employer', 'doi chu, chuyen chu, chuyen cong ty, doi cong ty, chuyen viec, doi viec'],
      ['beaten', 'bi danh, chu danh, danh toi, danh em, danh dap, bao hanh, hanh ha, nguoc dai'], ['help me', 'cuu, cuu toi, cuu voi, giup toi, giup do, giup voi'], ['danger', 'nguy hiem'],
      ['locked', 'bi nhot, bi khoa, nhot toi'], ['no food', 'khong cho an, bi bo doi'], ['ran away', 'bo tron, tron ra ngoai, bo tron khoi'],
      ['day off', 'ngay nghi, khong duoc nghi, nghi phep'], ['working hours', 'gio lam, lam them gio, tang ca'], ['go home', 've nuoc, ve nha, muon ve, ve viet nam'],
      ['fired', 'bi duoi, sa thai, bi sa thai, mat viec, cho nghi viec'], ['fees', 'phi moi gioi, phi xuat canh, tien phi'], ['agency', 'moi gioi, cong ty moi gioi, cong ty phai cu'],
      ['debt', 'tien no, vay no, mac no'], ['cheated', 'bi lua, lua dao'], ['forced labour', 'ep lam, bi ep, cuong buc lao dong, lao dong cuong buc'], ['trafficking', 'buon nguoi, mua ban nguoi'],
      ['police', 'cong an, canh sat'], ['arrested', 'bi bat, bat giu, tam giu'], ['deported', 'truc xuat'], ['visa', 'thi thuc'], ['permit', 'giay phep lao dong, the cu tru'],
      ['undocumented', 'bat hop phap, lao dong chui, bo hop dong, bo tron'], ['sick', 'om, bi om, benh, bi benh'], ['accident', 'tai nan, tai nan lao dong'], ['injured', 'bi thuong'],
      ['hospital', 'benh vien'], ['pregnant', 'co thai, mang thai, co bau'], ['died', 'tu vong, chet'], ['complaint', 'khieu nai, to cao, khieu kien'], ['lawyer', 'luat su'],
      ['embassy', 'dai su quan, lanh su quan, van phong kinh te van hoa'], ['union', 'cong doan'], ['family', 'gia dinh, vo chong'], ['maid', 'giup viec, giup viec nha, ho ly, cham soc nguoi gia'],
      ['farm', 'nong nghiep, nong trai, trang trai'], ['fishing', 'tau ca, danh ca, thuyen vien'], ['discrimination', 'phan biet doi xu'], ['harassment', 'quay roi'], ['raped', 'hiep dam'],
      ['rights', 'quyen, quyen loi'], ['contract', 'hop dong'], ['my', 'toi, em, cua toi']]},
    my: {name: 'မြန်မာ', words: [
      ['union', 'သမဂ္ဂ'], ['housing', 'နေစရာ, အဆောင်'], ['family', 'မိသားစု'], ['discrimination', 'ခွဲခြား'],
      ['salary', 'လစာ, လုပ်ခ, ရက်မှန်, ငွေမပေး'], ['unpaid', 'လစာမပေး, လုပ်ခမပေး, မရသေး'], ['passport', 'ပတ်စပို့, နိုင်ငံကူးလက်မှတ်'], ['employer', 'အလုပ်ရှင်, သူဌေး'],
      ['beaten', 'ရိုက်, နှိပ်စက်'], ['help me', 'ကူညီ, ကယ်ပါ'], ['police', 'ရဲက, ရဲစခန်း, ရဲတွေ'], ['arrested', 'ဖမ်းသွား, ဖမ်းခံရ, ဖမ်းဆီး'], ['deported', 'ပြန်ပို့'], ['go home', 'အိမ်ပြန်, ပြန်ချင်'],
      ['day off', 'နားရက်, အားလပ်ရက်, ပိတ်ရက်'], ['sick', 'နေမကောင်း, ဖျား, ဆေးကုသ'], ['accident', 'မတော်တဆ, ထိခိုက်'], ['hospital', 'ဆေးရုံ'], ['agency', 'ပွဲစား, အေးဂျင့်, အေဂျင်စီ'],
      ['debt', 'အကြွေး'], ['contract', 'စာချုပ်'], ['visa', 'ဗီဇာ'], ['permit', 'ပါမစ်, အလုပ်လုပ်ခွင့်'], ['fired', 'အလုပ်ထုတ်, အလုပ်ဖြုတ်'], ['change employer', 'အလုပ်ရှင်ပြောင်း'],
      ['complaint', 'တိုင်ကြား'], ['lawyer', 'ရှေ့နေ'], ['embassy', 'သံရုံး'], ['locked', 'ပိတ်ထား'], ['trafficking', 'လူကုန်ကူး'], ['fishing', 'ငါးဖမ်း'], ['farm', 'လယ်ယာ, စိုက်ပျိုး, ခြံ'], ['my', 'ကျွန်တော်, ကျွန်မ, ငါ']]},
    km: {name: 'ខ្មែរ', words: [
      ['farm', 'កសិកម្ម'], ['housing', 'កន្លែងស្នាក់នៅ'], ['union', 'សហជីព'], ['family', 'គ្រួសារ'], ['discrimination', 'រើសអើង'],
      ['salary', 'ប្រាក់ខែ, ប្រាក់ឈ្នួល'], ['unpaid', 'មិនបើក, មិនទាន់បើក, មិនឱ្យលុយ, មិនឲ្យលុយ'], ['passport', 'លិខិតឆ្លងដែន, ប៉ាស្ព័រ, ប៉ាសស្ព័រ'], ['employer', 'ថៅកែ, និយោជក, ចៅហ្វាយ'],
      ['beaten', 'វាយ, ធ្វើបាប'], ['help me', 'ជួយ'], ['police', 'ប៉ូលិស'], ['arrested', 'ចាប់ខ្លួន'], ['deported', 'បញ្ជូនត្រឡប់, និរទេស'], ['go home', 'ទៅផ្ទះ, ត្រឡប់ទៅស្រុក, ចង់ទៅស្រុក'],
      ['day off', 'ថ្ងៃឈប់សម្រាក, ឈប់សម្រាក'], ['sick', 'ឈឺ'], ['accident', 'គ្រោះថ្នាក់'], ['hospital', 'មន្ទីរពេទ្យ'], ['agency', 'មេខ្យល់, ក្រុមហ៊ុនជ្រើសរើស'], ['debt', 'បំណុល'],
      ['contract', 'កិច្ចសន្យា'], ['visa', 'ទិដ្ឋាការ'], ['complaint', 'ប្ដឹង, ពាក្យបណ្ដឹង'], ['lawyer', 'មេធាវី'], ['embassy', 'ស្ថានទូត'], ['trafficking', 'ជួញដូរមនុស្ស'], ['fishing', 'នេសាទ'],
      ['locked', 'ចាក់សោ, ឃុំខ្លួន'], ['my', 'ខ្ញុំ']]},
    th: {name: 'ภาษาไทย', words: [
      ['housing', 'ที่พัก, หอพัก'], ['family', 'ครอบครัว'], ['discrimination', 'เลือกปฏิบัติ'], ['union', 'สหภาพแรงงาน'], ['insurance', 'ประกัน'], ['undocumented', 'ผีน้อย, แรงงานผิดกฎหมาย'], ['arrested', 'โดนจับ'],
      ['salary', 'เงินเดือน, ค่าจ้าง, ค่าแรง'], ['unpaid', 'ไม่จ่าย, ค้างจ่าย, ไม่ได้รับเงิน'], ['passport', 'พาสปอร์ต, หนังสือเดินทาง'], ['employer', 'นายจ้าง, เถ้าแก่, เจ้านาย'],
      ['beaten', 'ทำร้าย, ทุบตี, ถูกตี, ตบหน้า, ถูกตบ, ถูกซ้อม'], ['help me', 'ช่วยด้วย, ช่วยฉัน, ช่วยผม, ช่วยหนู, ช่วยหน่อย'], ['police', 'ตำรวจ'], ['arrested', 'ถูกจับ, จับกุม'], ['deported', 'ส่งกลับ, เนรเทศ'],
      ['go home', 'กลับบ้าน, กลับไทย, อยากกลับ'], ['day off', 'วันหยุด'], ['sick', 'ป่วย, ไม่สบาย'], ['accident', 'อุบัติเหตุ'], ['injured', 'บาดเจ็บ'], ['hospital', 'โรงพยาบาล'],
      ['agency', 'นายหน้า, บริษัทจัดหางาน'], ['fees', 'ค่าหัว, ค่านายหน้า, ค่าบริการ'], ['debt', 'หนี้'], ['contract', 'สัญญาจ้าง'], ['visa', 'วีซ่า'], ['permit', 'ใบอนุญาตทำงาน'],
      ['fired', 'เลิกจ้าง, ไล่ออก'], ['change employer', 'เปลี่ยนนายจ้าง'], ['complaint', 'ร้องเรียน'], ['lawyer', 'ทนาย'], ['embassy', 'สถานทูต'], ['farm', 'ฟาร์ม, เกษตร, เก็บผลไม้'],
      ['fishing', 'ประมง, เรือประมง'], ['trafficking', 'ค้ามนุษย์'], ['forced labour', 'บังคับใช้แรงงาน'], ['raped', 'ข่มขืน'], ['locked', 'ขังไว้, กักขัง'], ['my', 'ฉัน, ผม, หนู']]},
    lo: {name: 'ພາສາລາວ', words: [
      ['salary', 'ເງິນເດືອນ, ຄ່າແຮງ, ຄ່າຈ້າງ'], ['unpaid', 'ບໍ່ຈ່າຍ'], ['employer', 'ນາຍຈ້າງ, ເຖົ້າແກ່'], ['passport', 'ໜັງສືຜ່ານແດນ, ພາສປອດ, ພາສະປອດ'], ['beaten', 'ທຸບຕີ, ຖືກຕີ, ທຳຮ້າຍ'],
      ['help me', 'ຊ່ວຍແດ່, ຊ່ວຍດ້ວຍ'], ['police', 'ຕຳຫຼວດ'], ['arrested', 'ຖືກຈັບ'], ['go home', 'ກັບບ້ານ'], ['day off', 'ວັນພັກ'], ['sick', 'ເຈັບປ່ວຍ, ບໍ່ສະບາຍ'], ['my', 'ຂ້ອຍ']]},
    // ---------- South Asia ----------
    ne: {name: 'नेपाली', words: [
      ['farm', 'बगान, पाम तेल, खेती, कृषि'], ['trafficking', 'बेचबिखन, मानव तस्करी'], ['union', 'युनियन'], ['housing', 'बस्ने ठाउँ, कोठामा, क्याम्प, आवास'], ['family', 'परिवार'], ['discrimination', 'भेदभाव'], ['insurance', 'बीमा'], ['fishing', 'माछा मार्ने'], ['maid', 'घरेलु'],
      ['salary', 'तलब, तलव, पारिश्रमिक, ज्याला, talab, jyala'], ['unpaid', 'तिरिएको छैन, तिरेन, दिएन, पाएको छैन, आएको छैन, aayeko chaina, paeko chaina, diyena'],
      ['passport', 'राहदानी, पासपोर्ट, rahadani'], ['employer', 'मालिक, साहु, कम्पनीले, malik, sahu, sahuji'], ['beaten', 'कुट्यो, कुटपिट, पिट्यो, कुट्छ, कुटे, kutyo, kutpit, pityo, kutchha'],
      ['help me', 'मद्दत, सहयोग गर्नु, बचाउ, maddat, bachau'], ['go home', 'घर फर्क, फर्किन, नेपाल फर्क, ghar farkin, ghar jana, farkina'], ['day off', 'बिदा, छुट्टी, chhutti, bida'],
      ['sick', 'बिरामी, birami'], ['accident', 'दुर्घटना'], ['hospital', 'अस्पताल'], ['police', 'प्रहरी, पुलिस, prahari'], ['arrested', 'पक्राउ, समात्यो, जेल'], ['visa', 'भिसा'],
      ['agency', 'एजेन्ट, म्यानपावर, दलाल'], ['debt', 'ऋण, rin'], ['fees', 'शुल्क, पैसा तिरें'], ['contract', 'करार, सम्झौता'], ['fired', 'निकाल्यो, निकालियो, काम छुट्यो'],
      ['change employer', 'कम्पनी फेर्न, मालिक फेर्न, कम्पनी बदल्न'], ['complaint', 'उजुरी, ujuri'], ['lawyer', 'वकिल'], ['embassy', 'दूतावास'], ['raped', 'बलात्कार'],
      ['locked', 'थुनेर, थुनिएको, थुन्यो'], ['no food', 'खाना दिँदैन, खाना दिदैन, खाना दिएन'], ['died', 'मृत्यु, मरे'], ['maid', 'घरेलु कामदार'], ['my', 'मेरो, मलाई, mero, malai']]},
    hi: {name: 'हिन्दी', words: [
      ['housing', 'कैंप, रहने की जगह, आवास, कमरा'], ['union', 'यूनियन'], ['family', 'परिवार, बीवी बच्चे'], ['discrimination', 'भेदभाव'], ['injured', 'चोट, घायल'], ['insurance', 'बीमा'], ['farm', 'खेती, फार्म'], ['trafficking', 'तस्करी'],
      ['salary', 'तनख्वाह, तनख़्वाह, तनखा, वेतन, सैलरी, पगार, मजदूरी, tankhwah, tankha, tankhah, pagar, majduri, mazdoori'], ['unpaid', 'नहीं दी, नहीं मिली, नहीं मिला, nahi mili, nahi di, nahi mila, paisa nahi'],
      ['passport', 'पासपोर्ट'], ['employer', 'मालिक, सेठ, कफील, कंपनी, seth, malik'], ['beaten', 'मारता, मुझे मारा, मार दिया, पीटा, पिटाई, मारपीट, marta, maarta, pitai, marpeet, maarpeet'],
      ['help me', 'मदद, बचाओ, madad, bachao, bachaao'], ['go home', 'घर जाना, घर वापस, वापस जाना, ghar jana, wapas jana, watan'], ['day off', 'छुट्टी, chutti, chhutti'],
      ['sick', 'बीमार, bimar, beemar'], ['accident', 'दुर्घटना, हादसा, hadsa'], ['hospital', 'अस्पताल'], ['police', 'पुलिस'], ['arrested', 'गिरफ्तार, गिरफ़्तार, पकड़ लिया, giraftar'],
      ['visa', 'वीज़ा, वीजा'], ['permit', 'इकामा, iqama'], ['agency', 'एजेंट, दलाल, dalal'], ['debt', 'कर्ज, क़र्ज़, karz, karza'], ['fees', 'फीस'], ['contract', 'अनुबंध, कॉन्ट्रैक्ट'],
      ['fired', 'निकाल दिया, नौकरी से निकाला, nikal diya'], ['complaint', 'शिकायत, shikayat'], ['lawyer', 'वकील, vakil, wakeel'], ['embassy', 'दूतावास, एम्बेसी'],
      ['raped', 'बलात्कार'], ['locked', 'बंद कर, कमरे में बंद, band kar diya'], ['no food', 'खाना नहीं, khana nahi'], ['died', 'मौत, मृत्यु, मर गया'], ['my', 'मेरा, मेरी, मुझे, mera, meri, mujhe']]},
    ur: {name: 'اردو', words: [
      ['housing', 'رہائش, کیمپ, کمرہ'], ['union', 'یونین'], ['family', 'خاندان, بیوی بچے, فیملی'], ['discrimination', 'امتیازی, امتیاز'], ['injured', 'چوٹ, زخمی'], ['insurance', 'انشورنس'], ['farm', 'کھیت, زراعت, فارم'], ['trafficking', 'انسانی اسمگلنگ, اسمگلنگ'], ['go home', 'وطن جانا, گھر جانا'],
      ['salary', 'تنخواہ, تنخواه, سیلری, مزدوری, tankhwah, tankhwa, tankha'], ['unpaid', 'نہیں ملی, نہیں دی, نہیں ملا, nahi mili, nahin mili, nahi di'], ['passport', 'پاسپورٹ'],
      ['employer', 'مالک, کفیل, سیٹھ, کمپنی, kafeel, malik'], ['beaten', 'مارتا, مجھے مارا, مار پیٹ, پیٹا, تشدد, marta, maar peet'], ['help me', 'مدد, بچاؤ, madad, bachao'],
      ['go home', 'گھر واپس, وطن واپس, واپس جانا, ghar wapas, watan wapas'], ['day off', 'چھٹی, chutti, chhutti'], ['sick', 'بیمار, bimar'], ['accident', 'حادثہ, حادثه'],
      ['hospital', 'ہسپتال'], ['police', 'پولیس'], ['arrested', 'گرفتار, giraftar'], ['visa', 'ویزا, ویزہ'], ['permit', 'اقامہ, اقامه'], ['abscond', 'ہروب, huroob'],
      ['agency', 'ایجنٹ, ایجنسی'], ['debt', 'قرض, قرضہ'], ['fees', 'فیس'], ['contract', 'معاہدہ, کنٹریکٹ'], ['fired', 'نکال دیا, نوکری سے نکالا'], ['change employer', 'کفیل بدل, کفالت بدل'],
      ['complaint', 'شکایت'], ['lawyer', 'وکیل'], ['embassy', 'سفارتخانہ, سفارت خانہ, ایمبیسی, قونصل خانہ'], ['locked', 'بند کر دیا, قید'], ['no food', 'کھانا نہیں'], ['raped', 'زیادتی'],
      ['my', 'میری, میرا, مجھے, meri, mera, mujhe']]},
    bn: {name: 'বাংলা', words: [
      ['farm', 'পাম বাগান, বাগানে, কৃষি, খামার'], ['trafficking', 'পাচার'], ['discrimination', 'বৈষম্য'], ['union', 'ইউনিয়ন'], ['housing', 'থাকার জায়গা, বাসস্থান, ক্যাম্প'], ['family', 'পরিবার'], ['insurance', 'বীমা'], ['fishing', 'মাছ ধরা'],
      ['salary', 'বেতন, মাইনে, সেলারি, বেতনের, beton, betan'], ['unpaid', 'দেয়নি, দেয়নি, দেয় না, দেয়না, পাইনি, dey nai, deyni, payni'], ['passport', 'পাসপোর্ট'],
      ['employer', 'মালিক, কফিল, কোম্পানি'], ['beaten', 'মারধর, মারছে, মেরেছে, পিটায়, পিটিয়েছে, নির্যাতন, mare, mardhor'], ['help me', 'সাহায্য, বাঁচান, বাচান, sahajjo'],
      ['go home', 'বাড়ি ফির, দেশে ফির, দেশে যেতে, বাড়ি যেতে'], ['day off', 'ছুটি'], ['sick', 'অসুস্থ'], ['accident', 'দুর্ঘটনা'], ['injured', 'আহত'], ['hospital', 'হাসপাতাল'],
      ['police', 'পুলিশ'], ['arrested', 'গ্রেপ্তার, গ্রেফতার, ধরে নিয়ে'], ['visa', 'ভিসা'], ['permit', 'আকামা, ইকামা'], ['agency', 'দালাল, এজেন্ট, রিক্রুটিং'], ['debt', 'ঋণ, ধার'],
      ['contract', 'চুক্তি'], ['fired', 'ছাঁটাই, বের করে দিয়েছে, চাকরি থেকে'], ['complaint', 'অভিযোগ'], ['lawyer', 'উকিল, আইনজীবী'], ['embassy', 'দূতাবাস, এম্বাসি'], ['raped', 'ধর্ষণ'],
      ['locked', 'আটকে রেখেছে, আটকে রাখে, বন্দি'], ['no food', 'খাবার দেয় না, খেতে দেয় না'], ['died', 'মারা গেছে, মৃত্যু'], ['maid', 'গৃহকর্মী'], ['my', 'আমার, আমাকে, amar, amake']]},
    si: {name: 'සිංහල', words: [
      ['rights', 'අයිතිවාසිකම්'], ['family', 'පවුල'], ['housing', 'නවාතැන'],
      ['salary', 'පඩිය, පඩි, වැටුප'], ['unpaid', 'ගෙව්වේ නැහැ, දුන්නේ නැහැ, ගෙවන්නේ නැහැ'], ['passport', 'ගමන් බලපත්‍රය, ගමන් බලපත්රය, පාස්පෝට්'],
      ['employer', 'ගෙදර අයිතිකරු, හාම්පුතා, හාමිනේ, මැඩම්, ස්පොන්සර්, ගෙදර අය'], ['beaten', 'ගහනවා, ගැහුවා, පහර, හිංසා'], ['help me', 'උදව්, බේරගන්න'],
      ['go home', 'ගෙදර යන්න, ලංකාවට එන්න, ආපහු එන්න'], ['day off', 'නිවාඩු'], ['sick', 'අසනීප, ලෙඩ'], ['accident', 'අනතුර'], ['hospital', 'රෝහල, ඉස්පිරිතාල'], ['police', 'පොලිසිය, පොලිස්'],
      ['arrested', 'අත්අඩංගුවට'], ['visa', 'වීසා'], ['agency', 'ඒජන්සි, ඒජන්ට්, නියෝජිත'], ['debt', 'ණය'], ['contract', 'ගිවිසුම'], ['complaint', 'පැමිණිලි'], ['lawyer', 'නීතිඥ'],
      ['embassy', 'තානාපති'], ['maid', 'ගෘහ සේවිකා, ගෘහ සේවය'], ['locked', 'කාමරේ වහලා, හිර කරලා'], ['no food', 'කෑම දෙන්නේ නැහැ'], ['my', 'මගේ, මට']]},
    ta: {name: 'தமிழ்', words: [
      ['housing', 'தங்குமிடம்'], ['family', 'குடும்ப'], ['discrimination', 'பாகுபாடு'], ['union', 'தொழிற்சங்க'],
      ['salary', 'சம்பளம், ஊதியம், கூலி'], ['unpaid', 'கொடுக்கவில்லை, தரவில்லை, வரவில்லை'], ['passport', 'கடவுச்சீட்ட, பாஸ்போர்ட'], ['employer', 'முதலாளி, கம்பெனி, ஸ்பான்சர், எஜமான்'],
      ['beaten', 'அடிக்கிற, அடித்த, அடிக்கிறான், துன்புறுத்த'], ['help me', 'உதவி, காப்பாற்று'], ['go home', 'ஊருக்கு, நாட்டுக்கு திரும்ப, வீட்டுக்கு போக'], ['day off', 'விடுமுறை, லீவு'],
      ['sick', 'உடம்பு சரியில்லை, நோய், காய்ச்சல்'], ['accident', 'விபத்து'], ['injured', 'காயம்'], ['hospital', 'மருத்துவமனை'], ['police', 'காவல், போலீஸ்'], ['arrested', 'கைது'],
      ['visa', 'விசா'], ['agency', 'ஏஜென்ட், முகவர்'], ['debt', 'கடன்'], ['contract', 'ஒப்பந்தம்'], ['fired', 'வேலையை விட்டு நீக்க, வேலை நீக்கம்'], ['complaint', 'புகார்'],
      ['lawyer', 'வழக்கறிஞர்'], ['embassy', 'தூதரகம்'], ['locked', 'அடைத்து வைத்த'], ['no food', 'சாப்பாடு கொடுக்க'], ['my', 'என், எனக்கு, என்னை']]},
    // ---------- East Asia ----------
    zh: {name: '中文', words: [
      ['family', '家人, 家屬, 眷屬'], ['migrant', '移工, 外勞'],
      ['salary', '薪水, 薪資, 薪资, 工資, 工资, 人工, 出糧, 出粮, 欠薪, 扣薪, 加班費, 加班费'], ['unpaid', '不給, 不给, 沒發, 没发, 不發, 不发, 沒給, 没给, 拖欠'], ['passport', '護照, 护照'],
      ['employer', '雇主, 僱主, 老闆, 老板, 頭家'], ['change employer', '轉換雇主, 轉換僱主, 换雇主, 轉雇主, 換雇主, 轉工, 转工'], ['agency', '仲介, 中介, 代理, 職業介紹所'],
      ['fees', '仲介費, 中介费, 服務費, 服务费'], ['beaten', '打我, 被打, 毆打, 殴打, 虐待'], ['help me', '救命, 幫我, 帮我, 求救, 幫幫我'], ['police', '報警, 报警, 警察'],
      ['arrested', '被抓, 逮捕, 拘留, 收容'], ['deported', '遣返, 遣送'], ['go home', '回家, 回國, 回国'], ['day off', '放假, 休假, 假日, 沒有休息, 没有休息, 休息日'],
      ['sick', '生病, 病了'], ['accident', '工傷, 工伤, 職災, 意外'], ['injured', '受傷, 受伤'], ['hospital', '醫院, 医院'], ['debt', '債務, 债务, 借款, 欠債'], ['contract', '合約, 合同, 契約'],
      ['visa', '簽證, 签证'], ['permit', '工作證, 居留證, 居留证'], ['fired', '解僱, 解雇, 開除, 开除, 炒魷魚'], ['complaint', '投訴, 投诉, 申訴, 申诉, 1955'], ['lawyer', '律師, 律师'],
      ['embassy', '大使館, 領事館, 领事馆, 辦事處, 办事处'], ['maid', '外傭, 外佣, 家庭幫傭, 家務移工, 看護, 看护, 家庭看護'], ['fishing', '漁工, 渔工, 漁船, 渔船'],
      ['farm', '農場, 农场, 農業, 农业'], ['trafficking', '人口販運, 人口贩卖, 人口販賣'], ['forced labour', '強迫勞動, 强迫劳动'], ['harassment', '性騷擾, 性骚扰'], ['raped', '強暴, 強姦, 强奸'],
      ['locked', '被關, 鎖起來, 关起来'], ['discrimination', '歧視, 歧视'], ['union', '工會, 工会'], ['run away', '逃跑, 逃逸, 失聯'], ['my', '我']]},
    ja: {name: '日本語', words: [
      ['family', '家族'], ['discrimination', '差別'], ['union', '労働組合, 組合'], ['housing', '寮, 住まい'],
      ['salary', '給料, 給与, 賃金, 残業代'], ['unpaid', '払ってくれない, 払わない, 未払い, もらえない'], ['passport', 'パスポート, 旅券'], ['employer', '会社, 社長, 雇い主, 雇用主'],
      ['beaten', '殴られ, 暴力, 叩かれ'], ['help me', '助けて'], ['police', '警察'], ['arrested', '逮捕, 捕まっ, 収容'], ['go home', '帰国, 帰りたい'], ['day off', '休み, 休日'],
      ['sick', '病気'], ['accident', '労災, 事故'], ['injured', 'けが, 怪我'], ['hospital', '病院'], ['agency', '監理団体, ブローカー, 送出機関'], ['debt', '借金'], ['contract', '契約'],
      ['visa', 'ビザ, 在留資格, 在留カード'], ['fired', '解雇, クビ'], ['change employer', '転職, 転籍'], ['complaint', '相談, 労働基準監督署'], ['lawyer', '弁護士'], ['embassy', '大使館'],
      ['harassment', 'セクハラ, パワハラ'], ['my', '私, わたし']]},
    ko: {name: '한국어', words: [
      ['discrimination', '차별'], ['family', '가족'], ['union', '노조, 노동조합'],
      ['salary', '월급, 임금, 급여, 퇴직금'], ['unpaid', '안 줘, 안줘, 체불, 못 받, 안 받'], ['passport', '여권'], ['employer', '사장, 고용주, 회사'], ['beaten', '때려, 때렸, 폭행, 맞았'],
      ['help me', '도와주세요, 살려'], ['police', '경찰'], ['arrested', '체포, 잡혀, 단속'], ['deported', '추방'], ['go home', '집에 가고, 귀국'], ['day off', '휴일, 쉬는 날'],
      ['sick', '아파, 아프'], ['accident', '산재, 사고'], ['injured', '다쳤'], ['hospital', '병원'], ['agency', '브로커, 송출'], ['debt', '빚'], ['contract', '계약'], ['visa', '비자'],
      ['fired', '해고'], ['change employer', '사업장 변경, 사업장변경'], ['complaint', '신고, 진정'], ['lawyer', '변호사'], ['embassy', '대사관'], ['farm', '농장, 농업'],
      ['fishing', '어선, 어업'], ['housing', '숙소, 기숙사'], ['my', '저, 제']]},
    // ---------- Middle East and Africa ----------
    ar: {name: 'العربية', words: [
      ['union', 'نقابة, نقابات'], ['housing', 'سكن, السكن, غرفة النوم'], ['family', 'عائلتي, عائلة, أسرتي, زوجتي وأولادي'], ['discrimination', 'تمييز, عنصرية'], ['insurance', 'تأمين, التأمين'], ['injured', 'إصابة, اصابة'], ['farm', 'مزرعة, زراعة'], ['fishing', 'قارب صيد, صيد السمك, بحار'], ['covered by labour law', 'يشمل نظام العمل, نظام العمل يشمل, قانون العمل يشمل, يشمل قانون العمل, مستثنى من نظام العمل, مستثناة من قانون العمل'],
      ['salary', 'راتب, الراتب, رواتب, معاش, أجري, أجور, الأجرة, فلوسي'], ['unpaid', 'لم يدفع, ما دفع, ما عطاني, ما يعطيني, ما استلمت, متأخرات'], ['passport', 'جواز, جوازي, الجواز'],
      ['employer', 'كفيل, الكفيل, كفيلي, صاحب العمل, المعزب, المعزبة, مدام, المدام'], ['change employer', 'أغير الكفيل, اغير الكفيل, تغيير الكفيل, غير الكفيل, نقل كفالة, نقل الكفالة, نقل كفالتي, أنقل كفالتي, انقل كفالتي, تنازل'],
      ['kafala', 'كفالة'], ['beaten', 'يضربني, تضربني, ضربني, ضرب, تعذيب, اعتداء, يعذبني'], ['help me', 'ساعدوني, ساعدني, النجدة, أنقذوني, انقذوني'], ['police', 'شرطة, الشرطة'],
      ['arrested', 'القبض, قبضوا, اعتقال, حبس, سجن, توقيف'], ['deported', 'ترحيل, تسفير, إبعاد'], ['abscond', 'هروب, بلاغ هروب, تغيب, انقطاع عن العمل'], ['go home', 'أرجع بلدي, ارجع بلدي, العودة إلى بلدي, تذكرة'],
      ['day off', 'إجازة, اجازة, عطلة, يوم راحة'], ['sick', 'مريض, مريضة, مرض'], ['accident', 'حادث, إصابة عمل, اصابة عمل'], ['hospital', 'مستشفى'], ['agency', 'مكتب استقدام, وكالة, سمسار'],
      ['fees', 'رسوم'], ['debt', 'ديون, دين علي, عليّ دين'], ['contract', 'عقد العمل, العقد'], ['visa', 'تأشيرة, فيزا'], ['permit', 'إقامة, اقامة, الإقامة'], ['fired', 'فصلني, فصلوني, تم فصلي, إنهاء خدمات, طردني'],
      ['complaint', 'شكوى, أشتكي, اشتكي, مكتب العمل, وزارة العمل'], ['lawyer', 'محامي, محامٍ'], ['embassy', 'سفارة, السفارة, قنصلية'], ['maid', 'عاملة منزلية, خادمة, شغالة, عمالة منزلية'],
      ['raped', 'اغتصاب'], ['harassment', 'تحرش'], ['locked', 'محبوسة, حبسوني, يقفل علي'], ['no food', 'لا يعطيني أكل, بدون أكل, ما في أكل'], ['trafficking', 'اتجار بالبشر'],
      ['forced labour', 'عمل قسري, سخرة'], ['rights', 'حقوقي'], ['my', 'أنا, انا']]},
    fa: {name: 'دری / فارسی', words: [
      ['family', 'خانواده'], ['discrimination', 'تبعیض'], ['union', 'اتحادیه'], ['housing', 'محل زندگی, خوابگاه'],
      ['salary', 'حقوقم, حقوق مرا, حقوقم را, مزدم, مزد من, دستمزد, معاش'], ['unpaid', 'نداده, نپرداخته, نمی‌دهد'], ['employer', 'کارفرما, صاحبکار, صاحب کار'], ['passport', 'پاسپورت, گذرنامه'],
      ['beaten', 'کتک, لت و کوب, لت وکوب, مرا زد'], ['help me', 'کمک, کمکم کنید'], ['police', 'پلیس'], ['arrested', 'دستگیر, بازداشت, زندان'], ['deported', 'دیپورت, رد مرز, اخراج از کشور'],
      ['go home', 'برگشتن, برگردم, وطن برگردم'], ['sick', 'مریض, بیمار'], ['accident', 'حادثه'], ['trafficking', 'قاچاق انسان'], ['permit', 'کارت اقامت, آمایش, اقامت'],
      ['undocumented', 'بدون مدرک, غیرقانونی'], ['lawyer', 'وکیل'], ['complaint', 'شکایت'], ['embassy', 'سفارت'], ['my', 'من, مرا']]},
    am: {name: 'አማርኛ', words: [
      ['family', 'ቤተሰብ'], ['discrimination', 'መድልዎ'], ['union', 'ማህበር'], ['rights', 'መብቴ, መብት'],
      ['salary', 'ደሞዝ, ደመወዝ, ደሞዜ, ደመወዜ'], ['unpaid', 'አልከፈለ, አልከፈለችኝም, አልከፈለኝም'], ['passport', 'ፓስፖር'], ['employer', 'አሰሪ, አሠሪ, ማዳም'], ['beaten', 'ደበደበ, ትደበድበ, ይደበድበ, ትመታኛለች, ይመታኛል, ድብደባ'],
      ['help me', 'እርዱኝ, እርዳታ, አድኑኝ'], ['police', 'ፖሊስ'], ['arrested', 'ታሰርኩ, ታሰረች, እስር ቤት'], ['go home', 'ወደ ሀገሬ, ሀገሬ መመለስ, መመለስ እፈልጋለሁ'], ['day off', 'እረፍት'],
      ['sick', 'ታምሜ, ህመም, ታመምኩ'], ['agency', 'ኤጀንሲ, ደላላ'], ['debt', 'ዕዳ, እዳ'], ['contract', 'የስራ ውል'], ['visa', 'ቪዛ'], ['permit', 'ኢቃማ'], ['embassy', 'ኤምባሲ, ቆንስላ'],
      ['lawyer', 'ጠበቃ'], ['complaint', 'አቤቱታ, ክስ'], ['maid', 'የቤት ሰራተኛ, ቤት ሰራተኛ'], ['locked', 'ተዘግቶብኝ, ቆለፈችብኝ'], ['no food', 'ምግብ አትሰጠኝም, ምግብ አይሰጠኝም'], ['my', 'እኔ']]},
    sw: {name: 'Kiswahili', words: [
      ['union', 'chama cha wafanyakazi'], ['family', 'familia'], ['discrimination', 'ubaguzi'], ['trafficking', 'nimeuzwa, biashara ya binadamu, usafirishaji haramu wa binadamu'],
      ['salary', 'mshahara, mishahara'], ['unpaid', 'hajanilipa, hakunilipa, sijalipwa, hajalipa, halipi'], ['passport', 'pasipoti, paspoti'], ['employer', 'mwajiri, bosi, mama mwenye nyumba'],
      ['beaten', 'ananipiga, alinipiga, kupigwa, kipigo, ananitesa, unyanyasaji'], ['help me', 'nisaidieni, nisaidie, msaada'], ['police', 'polisi'], ['arrested', 'nimekamatwa, kukamatwa, kufungwa jela'],
      ['go home', 'kurudi nyumbani, nirudi nyumbani, nataka kurudi'], ['day off', 'likizo, siku ya kupumzika'], ['sick', 'mgonjwa, ugonjwa'], ['accident', 'ajali'], ['agency', 'wakala, mawakala'],
      ['debt', 'deni'], ['contract', 'mkataba'], ['visa', 'viza'], ['fired', 'kufukuzwa, amenifukuza'], ['complaint', 'malalamiko, kulalamika'], ['lawyer', 'wakili'], ['embassy', 'ubalozi'],
      ['maid', 'mfanyakazi wa ndani, mfanyakazi wa nyumbani'], ['locked', 'nimefungiwa, amenifungia'], ['no food', 'hanipi chakula, sipewi chakula, bila chakula'], ['my', 'mimi, yangu, wangu']]},
    // ---------- The Americas ----------
    es: {name: 'Español', words: [
      ['union', 'sindicato'], ['family', 'familia'], ['discrimination', 'discriminacion'], ['housing', 'vivienda, alojamiento'], ['farm', 'en el campo, trabajo agricola'], ['fishing', 'pesca, pescador'],
      ['salary', 'salario, me pago, no me paga, no me pagan, no me pagaron, pago'], ['employer', 'patron, jefe, empleador'], ['beaten', 'me pega, me golpea, golpearon, maltrato'],
      ['help me', 'ayuda, ayudenme, auxilio'], ['police', 'policia, migra'], ['arrested', 'detuvo, detenido, detenida, arrestado'], ['deported', 'deportado, deportacion'],
      ['undocumented', 'sin papeles, indocumentado'], ['go home', 'regresar a mi pais, volver a casa'], ['day off', 'dia libre, descanso'], ['sick', 'enfermo, enferma'], ['accident', 'accidente'],
      ['agency', 'agencia, reclutador, enganchador'], ['debt', 'deuda'], ['contract', 'contrato'], ['fired', 'despedido, despedida, me corrieron'], ['complaint', 'queja, denuncia'],
      ['lawyer', 'abogado'], ['embassy', 'consulado, embajada'], ['maid', 'trabajadora del hogar, empleada domestica'], ['farm', 'jornalero, cosecha, campo agricola'],
      ['trafficking', 'trata de personas'], ['forced labour', 'trabajo forzoso'], ['my', 'mi, yo']]},
    pt: {name: 'Português', words: [
      ['union', 'sindicato'], ['family', 'familia'], ['discrimination', 'discriminacao'], ['housing', 'moradia, alojamento'],
      ['salary', 'salario, nao pagou, nao me paga'], ['employer', 'patrao, chefe, empregador'], ['beaten', 'me bate, bateu, agressao'], ['help me', 'socorro, me ajuda'], ['police', 'policia'],
      ['arrested', 'preso, presa'], ['deported', 'deportado'], ['go home', 'voltar para casa'], ['day off', 'folga'], ['sick', 'doente'], ['accident', 'acidente'], ['debt', 'divida'],
      ['fired', 'demitido, demitida'], ['complaint', 'denuncia'], ['lawyer', 'advogado'], ['embassy', 'embaixada'], ['forced labour', 'trabalho escravo, analogo a escravidao'], ['my', 'meu, minha, eu']]}
  },
  // Which language a script alone points to when no word matched (the first one listed wins).
  scripts: [[/[຀-໿]/, 'lo'], [/[฀-๿]/, 'th'], [/[ក-៿]/, 'km'], [/[က-႟]/, 'my'], [/[඀-෿]/, 'si'], [/[஀-௿]/, 'ta'],
    [/[ঀ-৿]/, 'bn'], [/[ऀ-ॿ]/, 'hi'], [/[ሀ-᎟]/, 'am'], [/[぀-ヿ]/, 'ja'], [/[가-힯]/, 'ko'], [/[一-鿿]/, 'zh'],
    [/[ٹڈڑںھہے]/, 'ur'], [/[پچژگکی]/, 'fa'], [/[؀-ۿ]/, 'ar']],
  // When a question names no country, a Korean or Japanese question is most likely about Korea or Japan.
  home: {ko: 'korea', ja: 'japan'},
  // A short note in the asker's language, shown above the answer when the page is in another language.
  // {page} is the language the records are shown in.
  note: {
    tl: {said: 'Naintindihan ng Ask IMR ang tanong mo. Ang mga tala sa ibaba ay nasa Ingles o Indonesian, may link sa opisyal na pinagmulan.', urgent: 'Kung nasa panganib ka ngayon, tumawag sa lokal na emergency number (pulis o ambulansya) o sa isa sa mga hotline sa ibaba. Ang kaligtasan mo ang una.'},
    ceb: {said: 'Nasabtan sa Ask IMR ang imong pangutana. Ang mga rekord sa ubos naa sa English o Indonesian, uban ang link sa opisyal nga tinubdan.', urgent: 'Kung naa ka sa peligro karon, tawag sa lokal nga emergency number (pulis o ambulansya) o sa usa sa mga hotline sa ubos. Ang imong kaluwasan ang una.'},
    ilo: {said: 'Naawatan ti Ask IMR ti saludsodmo. Dagiti rekord iti baba ket iti English wenno Indonesian, addaan link iti opisial a nagtaudan.', urgent: 'No adda ka iti peligro ita, tumawag iti lokal nga emergency number (polis wenno ambulansia) wenno iti maysa kadagiti hotline iti baba.'},
    vi: {said: 'Ask IMR đã hiểu câu hỏi của bạn. Các hồ sơ bên dưới bằng tiếng Anh hoặc tiếng Indonesia, kèm đường dẫn đến nguồn chính thức.', urgent: 'Nếu bạn đang gặp nguy hiểm, hãy gọi ngay số khẩn cấp tại nơi bạn ở (cảnh sát hoặc cấp cứu) hoặc một đường dây nóng bên dưới. An toàn của bạn là trên hết.'},
    my: {said: 'Ask IMR က သင့်မေးခွန်းကို နားလည်ပါသည်။ အောက်ပါမှတ်တမ်းများသည် အင်္ဂလိပ် သို့မဟုတ် အင်ဒိုနီးရှားဘာသာဖြင့်ဖြစ်ပြီး တရားဝင်ရင်းမြစ်လင့်ခ်များ ပါဝင်ပါသည်။', urgent: 'ယခု အန္တရာယ်ရှိနေပါက ဒေသခံ အရေးပေါ်ဖုန်း (ရဲ သို့မဟုတ် လူနာတင်ယာဉ်) သို့မဟုတ် အောက်ပါ အကူအညီဖုန်းတစ်ခုခုကို ချက်ချင်းခေါ်ပါ။ သင့်လုံခြုံရေးက အရင်ဆုံးဖြစ်သည်။'},
    km: {said: 'Ask IMR បានយល់សំណួររបស់អ្នក។ កំណត់ត្រាខាងក្រោមជាភាសាអង់គ្លេស ឬឥណ្ឌូនេស៊ី ព្រមទាំងតំណទៅប្រភពផ្លូវការ។', urgent: 'ប្រសិនបើអ្នកកំពុងមានគ្រោះថ្នាក់ សូមទូរស័ព្ទទៅលេខសង្គ្រោះបន្ទាន់ក្នុងតំបន់ (ប៉ូលិស ឬរថយន្តសង្គ្រោះ) ឬលេខជំនួយខាងក្រោម។ សុវត្ថិភាពរបស់អ្នកសំខាន់ជាងគេ។'},
    th: {said: 'Ask IMR เข้าใจคำถามของคุณแล้ว ข้อมูลด้านล่างเป็นภาษาอังกฤษหรือภาษาอินโดนีเซีย พร้อมลิงก์ไปยังแหล่งที่มาทางการ', urgent: 'หากคุณกำลังตกอยู่ในอันตราย ให้โทรหาหมายเลขฉุกเฉินในพื้นที่ (ตำรวจหรือรถพยาบาล) หรือสายด่วนด้านล่างทันที ความปลอดภัยของคุณสำคัญที่สุด'},
    lo: {said: 'Ask IMR ເຂົ້າໃຈຄຳຖາມຂອງທ່ານແລ້ວ. ຂໍ້ມູນຂ້າງລຸ່ມເປັນພາສາອັງກິດ ຫຼື ອິນໂດເນເຊຍ ພ້ອມລິ້ງໄປຫາແຫຼ່ງທາງການ.', urgent: 'ຖ້າທ່ານກຳລັງຢູ່ໃນອັນຕະລາຍ, ໃຫ້ໂທຫາເບີສຸກເສີນໃນທ້ອງຖິ່ນ (ຕຳຫຼວດ ຫຼື ລົດໂຮງໝໍ) ຫຼື ສາຍດ່ວນຂ້າງລຸ່ມທັນທີ.'},
    ne: {said: 'Ask IMR ले तपाईंको प्रश्न बुझ्यो। तलका अभिलेखहरू अंग्रेजी वा इन्डोनेसियाली भाषामा छन्, आधिकारिक स्रोतको लिंकसहित।', urgent: 'तपाईं अहिले खतरामा हुनुहुन्छ भने स्थानीय आपतकालीन नम्बर (प्रहरी वा एम्बुलेन्स) वा तलको कुनै हटलाइनमा तुरुन्त फोन गर्नुहोस्। तपाईंको सुरक्षा पहिलो हो।'},
    hi: {said: 'Ask IMR ने आपका सवाल समझ लिया है। नीचे दिए रिकॉर्ड अंग्रेज़ी या इंडोनेशियाई में हैं, आधिकारिक स्रोत के लिंक के साथ।', urgent: 'अगर आप अभी खतरे में हैं, तो स्थानीय आपातकालीन नंबर (पुलिस या एम्बुलेंस) या नीचे दी गई किसी हेल्पलाइन पर तुरंत फ़ोन करें। आपकी सुरक्षा सबसे पहले है।'},
    ur: {said: 'Ask IMR نے آپ کا سوال سمجھ لیا ہے۔ نیچے دیے گئے ریکارڈ انگریزی یا انڈونیشیائی زبان میں ہیں، سرکاری ذرائع کے لنک کے ساتھ۔', urgent: 'اگر آپ اس وقت خطرے میں ہیں تو مقامی ایمرجنسی نمبر (پولیس یا ایمبولینس) یا نیچے دی گئی کسی ہیلپ لائن پر فوراً فون کریں۔ آپ کی حفاظت سب سے پہلے ہے۔'},
    bn: {said: 'Ask IMR আপনার প্রশ্ন বুঝেছে। নিচের তথ্যগুলো ইংরেজি বা ইন্দোনেশীয় ভাষায়, সরকারি উৎসের লিংকসহ।', urgent: 'আপনি এখন বিপদে থাকলে স্থানীয় জরুরি নম্বরে (পুলিশ বা অ্যাম্বুলেন্স) বা নিচের কোনো হটলাইনে এখনই ফোন করুন। আপনার নিরাপত্তাই সবার আগে।'},
    si: {said: 'Ask IMR ඔබේ ප්‍රශ්නය තේරුම් ගත්තා. පහත වාර්තා ඉංග්‍රීසි හෝ ඉන්දුනීසියානු භාෂාවෙන් ඇති අතර නිල මූලාශ්‍රවලට සබැඳි ඇත.', urgent: 'ඔබ දැන් අනතුරක නම්, ප්‍රදේශයේ හදිසි අංකයට (පොලිසිය හෝ ගිලන් රථය) හෝ පහත ඇති උපකාරක අංකයකට වහාම අමතන්න. ඔබේ ආරක්ෂාව පළමුවැන්නයි.'},
    ta: {said: 'Ask IMR உங்கள் கேள்வியைப் புரிந்துகொண்டது. கீழே உள்ள பதிவுகள் ஆங்கிலம் அல்லது இந்தோனேசிய மொழியில், அதிகாரப்பூர்வ மூலங்களின் இணைப்புகளுடன் உள்ளன.', urgent: 'நீங்கள் இப்போது ஆபத்தில் இருந்தால், உள்ளூர் அவசர எண்ணை (காவல் அல்லது ஆம்புலன்ஸ்) அல்லது கீழே உள்ள உதவி எண்ணை உடனே அழையுங்கள். உங்கள் பாதுகாப்பே முதன்மை.'},
    zh: {said: 'Ask IMR 已經讀懂你的問題。以下資料是英文或印尼文，並附官方來源連結。', urgent: '如果你現在有危險，請立刻撥打當地緊急電話（警察或救護車），或下方的求助專線。你的安全最重要。'},
    ja: {said: 'Ask IMR はあなたの質問を理解しました。以下の記録は英語またはインドネシア語で、公式の情報源へのリンクがあります。', urgent: '今、危険な状況にある場合は、地元の緊急番号（警察・救急）か、下の相談窓口にすぐ電話してください。あなたの安全が第一です。'},
    ko: {said: 'Ask IMR가 질문을 이해했습니다. 아래 기록은 영어 또는 인도네시아어로 되어 있으며 공식 출처 링크가 있습니다.', urgent: '지금 위험한 상황이라면 현지 긴급 번호(경찰 또는 구급차)나 아래 상담 전화로 바로 연락하세요. 당신의 안전이 가장 중요합니다.'},
    ar: {said: 'فهم Ask IMR سؤالك. السجلات أدناه باللغة الإنجليزية أو الإندونيسية، مع روابط إلى المصادر الرسمية.', urgent: 'إذا كنت في خطر الآن، اتصل فورًا برقم الطوارئ المحلي (الشرطة أو الإسعاف) أو بأحد الخطوط الساخنة أدناه. سلامتك أولًا.'},
    fa: {said: 'Ask IMR سؤال شما را فهمید. سوابق زیر به زبان انگلیسی یا اندونزیایی است و پیوند منبع رسمی دارد.', urgent: 'اگر همین حالا در خطر هستید، فوراً با شمارهٔ اضطراری محلی (پلیس یا آمبولانس) یا یکی از خطوط کمک زیر تماس بگیرید. امنیت شما مهم‌تر از همه است.'},
    am: {said: 'Ask IMR ጥያቄዎን ተረድቷል። ከታች ያሉት መዝገቦች በእንግሊዝኛ ወይም በኢንዶኔዥያኛ ናቸው፣ ከኦፊሴላዊ ምንጭ ማገናኛ ጋር።', urgent: 'አሁን አደጋ ላይ ከሆኑ፣ ወዲያውኑ የአካባቢውን የአደጋ ጊዜ ቁጥር (ፖሊስ ወይም አምቡላንስ) ወይም ከታች ካሉት የእርዳታ መስመሮች አንዱን ይደውሉ። ደህንነትዎ ይቀድማል።'},
    sw: {said: 'Ask IMR imeelewa swali lako. Kumbukumbu zilizo hapa chini ziko kwa Kiingereza au Kiindonesia, pamoja na viungo vya vyanzo rasmi.', urgent: 'Ukiwa hatarini sasa, piga simu mara moja namba ya dharura ya eneo lako (polisi au gari la wagonjwa) au moja ya namba za msaada zilizo hapa chini. Usalama wako kwanza.'},
    es: {said: 'Ask IMR entendió tu pregunta. Los registros de abajo están en inglés o indonesio, con enlaces a las fuentes oficiales.', urgent: 'Si estás en peligro ahora, llama al número de emergencias local (policía o ambulancia) o a una de las líneas de ayuda de abajo. Tu seguridad es lo primero.'},
    pt: {said: 'O Ask IMR entendeu sua pergunta. Os registros abaixo estão em inglês ou indonésio, com links para as fontes oficiais.', urgent: 'Se você está em perigo agora, ligue para o número de emergência local (polícia ou ambulância) ou para uma das linhas de ajuda abaixo. Sua segurança vem primeiro.'}
  }
};
