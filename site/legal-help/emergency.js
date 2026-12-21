/* Emergency numbers (police, ambulance, fire) in countries where many migrant workers live.
   Each number was read on the official page named in `src` (for AE and KW, its text as a search engine shows it), on the date in `checked`.
   A country is listed only when an official page confirmed its number. Saudi Arabia is not listed yet:
   no official Saudi page with the numbers could be opened. Used by /legal-help/, the corridor and country
   pages (build/search-pages/helpbox.py) and the rights checklist (build/feature-pages/rights_checklist_data.py). */
window.IMR_EMERGENCY = {
  SG: { n: [["999", "Police", "Polisi"], ["70999", "SMS to police, if it is not safe to talk", "SMS ke polisi, jika tidak aman untuk bicara", "sms"], ["995", "Ambulance and fire", "Ambulans dan pemadam kebakaran"], ["70995", "SMS for ambulance or fire", "SMS untuk ambulans atau pemadam kebakaran", "sms"]],
    src: "police.gov.sg/contact-us; scdf.gov.sg/home/contact-us", checked: "2026-12-15" },
  HK: { n: [["999", "Police, ambulance and fire", "Polisi, ambulans dan pemadam kebakaran"]],
    src: "gov.hk, Getting Emergency Help", checked: "2026-12-15" },
  MY: { n: [["999", "Police, ambulance, fire and civil defence (MERS 999)", "Polisi, ambulans, pemadam kebakaran dan pertahanan sipil (MERS 999)"]],
    src: "malaysia.gov.my, MERS 999 Emergency Line", checked: "2026-12-15" },
  BN: { n: [["993", "Police", "Polisi"], ["991", "Ambulance", "Ambulans"], ["995", "Fire and rescue", "Pemadam kebakaran dan penyelamatan"]],
    src: "moh.gov.bn, Digital Services (emergency hotlines)", checked: "2026-12-15" },
  TW: { n: [["110", "Police", "Polisi"], ["119", "Ambulance and fire", "Ambulans dan pemadam kebakaran"]],
    src: "english.taichung.gov.tw (Taichung City Government)", checked: "2026-12-15" },
  KR: { n: [["112", "Police", "Polisi"], ["119", "Ambulance, fire and rescue", "Ambulans, pemadam kebakaran dan penyelamatan"], ["1345", "Immigration help line for foreigners (not for emergencies)", "Layanan imigrasi untuk orang asing (bukan untuk keadaan darurat)", "info"]],
    src: "police.go.kr/eng (Contacts for help)", checked: "2026-12-15" },
  JP: { n: [["110", "Police", "Polisi"], ["119", "Ambulance and fire", "Ambulans dan pemadam kebakaran"]],
    src: "pref.kagawa.lg.jp (Kagawa Prefecture leaflet on calling 110 and 119)", checked: "2026-12-15" },
  AE: { n: [["999", "Police", "Polisi"], ["998", "Ambulance", "Ambulans"], ["997", "Fire (civil defence)", "Pemadam kebakaran (pertahanan sipil)"]],
    src: "u.ae, Handling emergencies (official text read through a search listing; the page did not open in our browser)", checked: "2026-12-15" },
  KW: { n: [["112", "Police, ambulance and fire", "Polisi, ambulans dan pemadam kebakaran"]],
    src: "e.gov.kw, Essential services and emergencies (official text read through a search listing; the page refused our browser)", checked: "2026-12-15" },
  BH: { n: [["999", "Police, ambulance and fire (free call)", "Polisi, ambulans dan pemadam kebakaran (gratis)"]],
    src: "bahrain.bh, Emergency Call Centre", checked: "2026-12-15" },
  OM: { n: [["9999", "Police, ambulance and fire", "Polisi, ambulans dan pemadam kebakaran"]],
    src: "gov.om, Emergency numbers", checked: "2026-12-15" },
  QA: { n: [["999", "Police, ambulance and fire", "Polisi, ambulans dan pemadam kebakaran"], ["112", "Worldwide emergency number (also works from mobile phones)", "Nomor darurat internasional (juga bisa dari ponsel)"]],
    src: "hukoomi.gov.qa (Qatar Government Portal), Useful numbers", checked: "2026-12-18" }
};
