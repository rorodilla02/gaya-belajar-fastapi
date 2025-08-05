description_dict = {
    "Visual": """Individu dengan gaya belajar visual cenderung baik dalam menyerap dan memproses informasi jika disajikan dalam bentuk yang dapat mereka lihat. Otak mereka sangat kuat dalam mengolah gambar, warna, bentuk, dan pola dibandingkan dengan kata-kata saja. Mereka cenderung lebih suka melihat dan membaca karena mereka dapat lebih mengingat apa yang mereka lihat, karena itu catatan mereka juga sering kali rapi dan terstruktur dengan baik. Namun, mereka juga cukup sensitif terhadap lingkungan sehingga mereka bisa terdistraksi oleh kekacauan visual atau lingkungan yang tidak rapi di sekitarnya.""",
    "Auditory": """Individu dengan gaya belajar auditori baik dalam memahami dan mengingat informasi ketika disajikan dalam bentuk suara, perkataan, dan pendengaran. Otak mereka mampu mengingat intonasi, ritme, dan struktur bahasa dengan baik sehingga unggul dalam komunikasi verbal dan mendengarkan penjelasan. Mereka senang berpartisipasi dalam diskusi kelompok, bertanya, dan menjelaskan ide-ide mereka secara lisan. Lingkungan yang terlalu bising dapat sangat mengganggu konsentrasi mereka, namun backsound tertentu (seperti musik instrumental yang tenang) dapat membantu mereka tetap fokus.""",
    "Kinesthetic": """Individu dengan gaya belajar kinestetik adalah pembelajar yang "melakukan." Mereka menyerap informasi terbaik ketika terlibat secara fisik, bergerak, menyentuh, atau merasakan pengalaman langsung terkait materi yang dipelajari. Otak mereka paling efektif memproses informasi melalui pengalaman motorik dan sensorik. Mereka cenderung sulit duduk diam dalam waktu lama dan sering gelisah, karena mereka perlu bergerak untuk memahami dan mengingat. Mereka juga sangat praktis dan berorientasi pada tindakan.""",
    "Visual-Auditory": """Individu dengan gaya belajar Visual-Auditori paling efektif memahami dan mengingat informasi ketika disajikan dalam bentuk yang dapat mereka lihat dan kemudian diperkuat dengan apa yang mereka dengar. Otak mereka sangat kuat dalam memproses data visual seperti gambar, diagram, dan teks, dan kemudian menggunakan informasi auditori untuk mengkonsolidasikan pemahaman tersebut. Mereka cenderung memulai proses belajar dengan melihat dan mengorganisir informasi secara visual, lalu melengkapinya dengan penjelasan lisan.""",
    "Visual-Kinesthetic": """Individu dengan gaya belajar Visual-Kinestetik paling efektif memahami dan mengingat informasi ketika mereka melihat materi dan kemudian melakukan sesuatu yang melibatkan fisik untuk memperkuat pemahaman tersebut. Mereka sangat kuat dalam memproses gambar, diagram, dan teks, dan kemudian membutuhkan aktivitas fisik atau pengalaman langsung untuk mengkonsolidasikan apa yang telah mereka lihat. Mereka cenderung memulai proses belajar dengan mengamati atau membaca, lalu mempraktekkannya.""",
    "Auditory-Visual": """Individu dengan gaya belajar Auditori-Visual paling efektif memahami dan mengingat informasi ketika disajikan dalam bentuk suara (perkataan, diskusi, rekaman), dan kemudian diperkuat dengan apa yang mereka lihat. Otak mereka unggul dalam mengingat intonasi, ritme, dan struktur bahasa. Mereka cenderung memulai proses belajar dengan mendengarkan dan memproses informasi secara verbal, lalu menggunakan visualisasi untuk mengorganisir atau memperjelas konsep yang sudah mereka dengar.""",
    "Auditory-Kinesthetic": """Individu dengan gaya belajar Auditori-Kinestetik paling efektif memahami dan mengingat informasi ketika mereka mendengar penjelasan atau diskusi, dan kemudian melakukan atau bergerak sebagai respons untuk mengkonsolidasikan pemahaman tersebut. Otak mereka unggul dalam memproses informasi melalui suara, ritme, dan percakapan. Aktivitas fisik atau pengalaman langsung berfungsi sebagai cara untuk menginternalisasi apa yang telah mereka dengar dan memahaminya lebih dalam.""",
    "Kinesthetic-Visual": """Individu dengan gaya belajar Kinestetik-Visual paling efektif memahami dan mengingat informasi ketika mereka melakukan sesuatu secara fisik, dan kemudian melihat representasi visual dari pengalaman tersebut. Otak mereka paling baik memproses informasi melalui gerakan, sentuhan, dan pengalaman langsung. Visualisasi berfungsi sebagai alat untuk mengorganisir, merefleksikan, atau memperjelas apa yang telah mereka alami secara fisik. Mereka cenderung mencoba dulu, baru melihat hasilnya.""",
    "Kinesthetic-Auditory": """Individu dengan gaya belajar Kinestetik-Auditori paling efektif memahami dan mengingat informasi ketika mereka melakukan sesuatu secara fisik, dan kemudian mendengar penjelasan atau diskusi untuk memperjelas atau menguatkan pengalaman tersebut. Otak mereka paling baik memproses informasi melalui gerakan, sentuhan, dan pengalaman langsung. Penjelasan lisan atau diskusi berfungsi sebagai alat untuk merefleksikan, mengorganisir, atau menambahkan detail pada apa yang telah mereka alami secara fisik. Mereka cenderung mencoba dulu, lalu mendengarkan penjelasannya."""
}

recommendation_dict = {
    "Visual": [
        "Membuat peta konsep (mind map) atau diagram",
        "Menonton video tutorial atau ilustrasi penjelasan",
        "Membuat catatan dengan highlight warna",
        "Membuat flashcard dari materi yang dipelajari"
    ],
    "Auditory": [
        "Mendengarkan podcast atau rekaman",
        "Membaca materi dengan suara keras",
        "Melakukan diskusi kelompok atau tanya jawab",
        "Menggunakan teknik mnemonic berbasis suara (menggunakan lagu, rima, atau akronim)"
    ],
    "Kinesthetic": [
        "Melakukan praktik langsung dan eksperimen",
        "Menggunakan alat peraga tertentu (seperti model 3D)",
        "Membuat catatan fisik (menulis tangan, mengetik, post-it)",
        "Berjalan sambil menghafal atau menggunakan gestur tubuh"
    ],
    "Visual-Auditory": [
        "Menonton video edukasi dengan subtitle",
        "Diskusi sambil mencatat",
        "Gunakan audio-visual dalam belajar",
        "Membuat peta konsep sambil mendengarkan penjelasan"
    ],
    "Visual-Kinesthetic": [
        "Melihat video demonstrasi lalu mempraktekkannya sendiri",
        "Terapkan teori dalam praktik langsung",
        "Gunakan alat bantu visual dalam tugas praktik",
        "Membuat diagram atau mindmap lalu coba buat prototype-nya"
    ],
    "Auditory-Kinesthetic": [
        "Diskusi aktif sambil praktik dengan gestur tubuh",
        "Rekam suara penjelasanmu sambil mencoba latihan",
        "Membaca materi dengan suara keras sambil coba mempraktekkna konsepnya",
        "Menggunakan teknik mnemonic (buat lagu atau rima) sambil melakukan gerakan tertentu"
    ],
    "Kinesthetic-Auditory": [
        "Belajar sambil menjelaskan secara lisan",
        "Gunakan praktik nyata disertai penjelasan verbal",
        "Ulangi tugas sambil berbicara atau berdiskusi",
        "Belajar ke lapangan langsung lalu diskusikan pengalamanmu atau rekam dalam bentuk audio"
    ],
    "Kinesthetic-Visual": [
        "Gunakan alat visual (grafik, skema) sambil praktik",
        "Tulis ulang langkah saat melakukan kegiatan",
        "Gabungkan eksperimen dan media visual dari hasil eksperimen",
        "Belajar sambil bergerak sambil membayangkan diri kita dalam materi yang sedang kita pelajari"
    ],
    "Auditory-Visual": [
        "Mendengarkan penjelasan sambil membuat catatan kunci sederhana",
        "Membaca materi dengan suara keras sambil mebayangkan visualisasinya",
        "Diskusi sambil membuat visualisasinya",
        "Mengubah teks menjadi audio diikuti dengan visualisasi materinya"
    ]
}

icon_dict = {
    "Visual": "visual.png",
    "Auditory": "auditory.png",
    "Kinesthetic": "kinesthetic.png",
    "Visual-Auditory": "visual-auditory.png",
    "Visual-Kinesthetic": "visual-kinesthetic.png",
    "Auditory-Visual": "auditory-visual.png",
    "Auditory-Kinesthetic": "auditory-kinesthetic.png",
    "Kinesthetic-Visual": "kinesthetic-visual.png",
    "Kinesthetic-Auditory": "kinesthetic-auditory.png",
}