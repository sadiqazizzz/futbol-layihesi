-- 1. Liqalar üzrə oyun sayı və orta qol sayı
SELECT liqa, COUNT(*) AS oyun_sayi, ROUND(AVG(umumi_qol), 2) AS orta_qol
FROM oyunlar
GROUP BY liqa
ORDER BY orta_qol DESC;

-- 2. Ev oyunlarında ən çox qol vuran komandalar
SELECT ev_komanda, COUNT(*) AS oyun_sayi, SUM(ev_qol) AS toplam_ev_qolu
FROM oyunlar
GROUP BY ev_komanda
ORDER BY toplam_ev_qolu DESC;

-- 3. Orta azarkeş sayı 48,000-dən çox olan liqalar
SELECT liqa, ROUND(AVG(azarkes), 0) AS orta_azarkes
FROM oyunlar
GROUP BY liqa
HAVING AVG(azarkes) > 48000;