let currentSoal = 1; // Soal dimulai dari 1
let totalSoal; 
const formIdPrefix = 'Q'; // Asumsi ID input tersembunyi adalah Q1, Q2, dst.

document.addEventListener("DOMContentLoaded", () => {
    // Pastikan semua elemen ada sebelum diakses
    const soalElements = document.querySelectorAll('.soal');
    totalSoal = soalElements.length; 

    if (totalSoal === 0) {
        console.error("Tidak ada elemen soal ditemukan. Pastikan ada div dengan class 'soal' di HTML.");
        return; 
    }

    window.tampilkanSoal(currentSoal); 
});

window.tampilkanSoal = function(no) {
    document.querySelectorAll(".soal").forEach((soal) => {
        soal.classList.add("hidden");
    });

    const currentSoalElement = document.getElementById(`soal-${no}`);
    if (currentSoalElement) {
        currentSoalElement.classList.remove("hidden");
    } else {
        console.error(`Elemen soal-${no} tidak ditemukan.`);
        return; 
    }

    const prevBtn = document.getElementById("prevBtn");
    const nextBtn = document.getElementById("nextBtn");
    
    if (prevBtn) {
        prevBtn.classList.toggle("hidden", no === 1);
    }
    
    if (nextBtn) {
        nextBtn.classList.remove("hidden"); // Selalu tampilkan kecuali di akhir
        if (no === totalSoal) {
            nextBtn.textContent = "Lihat Hasil";
            nextBtn.type = "button"; // Tetap button, biar submit manual di JS
        } else {
            nextBtn.textContent = "Selanjutnya";
            nextBtn.type = "button"; 
        }
    }

    // --- Pembaruan Progress Text (Nomor Soal) ---
    const progressText = document.getElementById("progressText");
    if (progressText) {
        progressText.innerText = `Soal ${no} dari ${totalSoal}`;
    }

    // --- Pembaruan Progress Bar ---
    const progressBar = document.getElementById("progressBar");
    const progressPercent = document.getElementById("progressPercent");

    if (progressBar && progressPercent) {
        const answered_question = no - 1;
        const progressValue = (answered_question / totalSoal) * 100;
        
        progressPercent.innerText = `${Math.round(progressValue)}%`;
        progressBar.style.width = `${progressValue}%`;
    } else {
        console.error("Elemen progress bar atau progress percent tidak ditemukan.");
    }
    
    highlightSelectedOption(no);
};

window.nextSoal = function() {
    const currentSoalInput = document.getElementById(`${formIdPrefix}${currentSoal}`); 
    if (!currentSoalInput || currentSoalInput.value === '') {
        const currentSoalDiv = document.getElementById(`soal-${currentSoal}`);
        if (currentSoalDiv) {
            currentSoalDiv.classList.add('animate-shake');
            currentSoalDiv.addEventListener('animationend', () => {
                currentSoalDiv.classList.remove('animate-shake');
            }, { once: true });
        }
        alert('Mohon pilih jawaban untuk pertanyaan ini sebelum melanjutkan.');
        return; 
    }

    if (currentSoal < totalSoal) {
        currentSoal++;
        window.tampilkanSoal(currentSoal); 
    } else if (currentSoal === totalSoal) {
        document.getElementById('kuesionerForm').submit();
    }
};

window.prevSoal = function() {
    if (currentSoal > 1) {
        currentSoal--;
        window.tampilkanSoal(currentSoal);
    }
};

window.pilih = function(qid, value, btn) {
    document.getElementById(qid).value = value;
    
    btn.parentElement.querySelectorAll(".btn-option").forEach(b => {
        b.classList.remove("active"); 
    });
    btn.classList.add("active");

    if (currentSoal < totalSoal) {
        setTimeout(() => { 
            window.nextSoal(); 
        }, 300); 
    } else if (currentSoal === totalSoal) {
        setTimeout(() => {
            document.getElementById('kuesionerForm').submit();
        }, 300);
    }
};

function highlightSelectedOption(soalNo) {
    const soalId = `${formIdPrefix}${soalNo}`; 
    const inputHidden = document.getElementById(soalId);
    const selectedValue = inputHidden ? inputHidden.value : '';

    const currentSoalElement = document.getElementById(`soal-${soalNo}`);
    if (currentSoalElement) {
        const allButtonsInSoal = currentSoalElement.querySelectorAll(".btn-option");
        allButtonsInSoal.forEach(btn => {
            btn.classList.remove("active"); 
            if (btn.dataset.value === selectedValue) {
                btn.classList.add("active");
            }
        });
    }
}

// --- Unduh JPG dan Sebarkan Tautan ---
document.addEventListener('DOMContentLoaded', () => {
    const downloadImgBtn = document.getElementById('downloadImgBtn'); // Sudah diubah jadi Img
    const shareLinkBtn = document.getElementById('shareLinkBtn'); 
    const gayaBelajarSpan = document.querySelector('h2.text-primary'); 
    const contentToPrintElement = document.getElementById('contentToPrint'); 

    const shareModal = document.getElementById('shareModal');
    const shareUrlInput = document.getElementById('shareUrlInput');
    const copyLinkBtn = document.getElementById('copyLinkBtn');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const shareButtons = document.querySelectorAll('.share-btn'); 

    // Logika Unduh JPG 
    if (downloadImgBtn && gayaBelajarSpan && contentToPrintElement) { 
        downloadImgBtn.addEventListener('click', async function (e) { 
            e.preventDefault(); 

            const gayaBelajar = gayaBelajarSpan.textContent; 

            const buttonContainer = document.querySelector('.no-print'); 
            let originalDisplay = ''; 

            if (buttonContainer) {
                originalDisplay = buttonContainer.style.display; 
                buttonContainer.style.display = 'none'; 
            }

            const html2canvasOptions = { 
                scale: 3, 
                logging: true, 
                dpi: 300, 
                letterRendering: true,
                useCORS: true, 
                windowHeight: contentToPrintElement.scrollHeight, 
                windowWidth: contentToPrintElement.scrollWidth, 
                scrollY: 0, 
                scrollX: 0,
            };

            this.textContent = "Mempersiapkan JPG...";
            this.classList.add('opacity-70', 'cursor-not-allowed'); 

            try {
                const canvas = await html2canvas(contentToPrintElement, html2canvasOptions);
                const imageUrl = canvas.toDataURL('image/jpeg', 0.9); 

                const link = document.createElement('a');
                link.href = imageUrl;
                link.download = `Hasil_Gaya_Belajar_${gayaBelajar.replace(/\s/g, '_')}.jpg`;
                document.body.appendChild(link); 
                link.click(); 
                document.body.removeChild(link); 
                console.log("Gambar berhasil diunduh.");

            } catch (error) {
                console.error("Error saat membuat Gambar:", error);
                alert("Gagal membuat Gambar. Coba lagi nanti. Cek konsol untuk detail error.");
            } finally {
                this.textContent = "Unduh Hasil"; 
                this.classList.remove('opacity-70', 'cursor-not-allowed');
                if (buttonContainer) {
                    buttonContainer.style.display = originalDisplay; 
                }
            }
        });
    }

    // --- Logika Pop-up Sebarkan Tautan ---
    if (shareLinkBtn && shareModal && gayaBelajarSpan && shareUrlInput && copyLinkBtn && closeModalBtn) { 
        shareLinkBtn.addEventListener('click', function (e) {
            e.preventDefault();
            
            const gayaBelajar = gayaBelajarSpan.textContent;
            const baseUrl = window.location.href.split('?')[0]; 
            const shareableUrl = `${baseUrl}?gaya=${encodeURIComponent(gayaBelajar)}`; 
            
            shareUrlInput.value = shareableUrl; 
            shareModal.classList.remove('hidden'); 
            shareModal.classList.add('active'); 
        });

        copyLinkBtn.addEventListener('click', async function() {
            try {
                await navigator.clipboard.writeText(shareUrlInput.value);
                console.log('Tautan berhasil disalin ke clipboard:', shareUrlInput.value);
                const originalText = this.textContent;
                this.textContent = "Tautan Disalin!";
                this.classList.add('bg-green-500', 'hover:bg-green-600'); 
                setTimeout(() => {
                    this.textContent = originalText;
                    this.classList.remove('bg-green-500', 'hover:bg-green-600');
                }, 2000); 
            } catch (err) {
                console.error('Gagal menyalin tautan ke clipboard:', err);
                alert('Gagal menyalin tautan. Silakan salin secara manual: ' + shareUrlInput.value);
            }
        });

        closeModalBtn.addEventListener('click', function() {
            shareModal.classList.remove('active');
            setTimeout(() => {
                shareModal.classList.add('hidden');
            }, 300); 
        });

        // Event listener untuk tombol-tombol share media sosial
        shareButtons.forEach(button => {
            button.addEventListener('click', function() {
                const platform = this.dataset.platform;
                const shareUrl = shareUrlInput.value; 
                const shareText = `Yuk, ketahui gaya belajarmu! Gaya belajarku adalah ${gayaBelajarSpan.textContent}. Cek hasilnya di:`;
                const shareTitle = `Hasil Tes Gaya Belajar: ${gayaBelajarSpan.textContent}`;

                let url = '';
                switch(platform) {
                    case 'facebook':
                        url = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(shareUrl)}&quote=${encodeURIComponent(shareText)}`;
                        break;
                    case 'x': 
                        url = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}&url=${encodeURIComponent(shareUrl)}`;
                        break;
                    case 'whatsapp':
                        url = `https://api.whatsapp.com/send?text=${encodeURIComponent(shareText)}%0A${encodeURIComponent(shareUrl)}`;
                        break;
                    case 'telegram':
                        url = `https://t.me/share/url?url=${encodeURIComponent(shareUrl)}&text=${encodeURIComponent(shareText)}`;
                        break;
                    // KASUS KHUSUS UNTUK INSTAGRAM DAN TIKTOK
                    case 'instagram-info':
                        alert('Untuk berbagi ke Instagram, silakan ambil tangkapan layar (screenshot) halaman ini, lalu unggah secara manual. Jangan lupa tempelkan tautan yang sudah disalin!');
                        window.open('https://www.instagram.com/', '_blank'); 
                        return; 
                    case 'tiktok-info':
                        alert('Untuk berbagi ke TikTok, silakan ambil tangkapan layar (screenshot) halaman ini, lalu unggah secara manual. Jangan lupa tempelkan tautan yang sudah disalin!');
                        window.open('https://www.tiktok.com/', '_blank');
                        return;
                    default:
                        alert('Platform berbagi tidak didukung langsung dari web untuk posting gambar.');
                        return;
                }
                
                // Jika bukan Instagram/TikTok, buka jendela share
                window.open(url, '_blank', 'width=600,height=400');
            });
        });

        // Opsional: Tutup modal jika overlay diklik (kecuali konten modalnya)
        shareModal.addEventListener('click', function(e) {
            if (e.target === shareModal) {
                shareModal.classList.remove('active');
                setTimeout(() => {
                    shareModal.classList.add('hidden');
                }, 300);
            }
        });
    }
});