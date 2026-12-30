/* Read-aloud voice for the Clinic, the self-checks and the picture guides: one place, so they all sound the same.
   Phones have many voices. Left to itself the browser often takes a robotic one (on iPhone: Eddy, Flo, Reed and the
   other "Eloquence" voices, or joke voices like Bubbles). This picks the most natural voice the phone has for the
   language: Premium/Enhanced/Neural/Natural first, then the system's own default, never a novelty voice.
   Use: IMRVoice.speak(text, 'id-ID', onend); IMRVoice.stop(); IMRVoice.ok (false when the phone cannot speak).
   Recordings by a team member sound best: IMRVoice.play('/audio/clinic/clinic-id-where.mp3', text, 'id-ID', onend) plays the
   clip, and if it is missing or does not start within 3 seconds (weak network), reads the text with the phone voice instead. */
(function () {
  var S = window.speechSynthesis, ok = !!(S && window.SpeechSynthesisUtterance);
  var BAD = /\b(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox|Deranged|Hysterical|Pipe Organ|Eddy|Flo|Grandma|Grandpa|Reed|Rocko|Sandy|Shelley|eSpeak)\b/i;
  var voices = [];
  function load() { try { voices = S.getVoices() || []; } catch (e) { voices = []; } }
  if (ok) { load(); if (S.addEventListener) S.addEventListener('voiceschanged', load); else S.onvoiceschanged = load; }

  function score(v, lang) {
    var want = lang.toLowerCase(), have = (v.lang || '').toLowerCase().replace('_', '-'), n = v.name || '', s = 0;
    if (have === want) s += 50; else if (have.split('-')[0] === want.split('-')[0]) s += 40; else return -1;
    if (BAD.test(n)) return -1;
    if (/premium/i.test(n)) s += 40;
    else if (/enhanced|neural|natural|wavenet/i.test(n)) s += 30;
    else if (/siri/i.test(n)) s += 25;
    else if (/google|microsoft .*online/i.test(n)) s += 20;
    if (v.localService) s += 3;   // works without internet
    if (v['default']) s += 5;
    return s;
  }
  function pick(lang) {
    if (!voices.length) load();
    var best = null, top = -1;
    voices.forEach(function (v) { var s = score(v, lang); if (s > top) { top = s; best = v; } });
    return best;
  }
  function speak(text, lang, onend) {
    if (!ok) return null;
    S.cancel();
    var u = new SpeechSynthesisUtterance(text), v = pick(lang || 'en-GB');
    u.lang = v ? v.lang : (lang || 'en-GB');
    if (v) u.voice = v;
    u.rate = 0.95; u.pitch = 1;
    if (onend) { u.onend = onend; u.onerror = onend; }
    S.speak(u);
    return u;
  }
  var clip = null;
  function stop() { if (clip) { try { clip.pause(); } catch (e) {} clip = null; } if (ok) S.cancel(); }
  function play(url, text, lang, onend) {
    stop();
    var a = new Audio(), started = false, gone = false, me;
    function fallback() { if (gone || started) return; gone = true; try { a.pause(); a.removeAttribute('src'); } catch (e) {} if (clip === a) clip = null; speak(text, lang, onend); }
    a.preload = 'auto'; a.src = url; clip = me = a;
    a.onplaying = function () { started = true; };
    a.onended = function () { if (clip === me) clip = null; if (onend) onend(); };
    a.onerror = fallback;
    setTimeout(fallback, 3000);
    var p = a.play(); if (p && p.catch) p.catch(fallback);
    return a;
  }
  window.IMRVoice = { ok: ok, speak: speak, play: play, pick: pick, stop: stop, speaking: function () { return (clip && !clip.paused) || (ok && S.speaking); } };
})();
