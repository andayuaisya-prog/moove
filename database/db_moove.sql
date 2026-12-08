-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 02, 2026 at 02:01 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_moove`
--

-- --------------------------------------------------------

--
-- Table structure for table `jadwal_kuliah`
--

CREATE TABLE `jadwal_kuliah` (
  `id_jadwal_kuliah` int(11) NOT NULL,
  `id_ruang` int(11) NOT NULL,
  `prodi` varchar(100) NOT NULL,
  `kelas` varchar(20) NOT NULL,
  `mata_kuliah` varchar(150) NOT NULL,
  `dosen` varchar(150) NOT NULL,
  `tanggal` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `jadwal_kuliah`
--

INSERT INTO `jadwal_kuliah` (`id_jadwal_kuliah`, `id_ruang`, `prodi`, `kelas`, `mata_kuliah`, `dosen`, `tanggal`, `jam_mulai`, `jam_selesai`) VALUES
(1, 1, 'Matematika', 'A', 'Kalkulus II', 'Dr. Made Surya', '2026-12-02', '08:00:00', '10:00:00'),
(2, 2, 'Statistika', 'B', 'Aljabar Linear', 'Dr. Ni Luh Putri', '2026-12-02', '10:00:00', '12:00:00'),
(3, 6, 'Statistika', 'A', 'Teori Probabilitas', 'Prof. Agus Hadi', '2026-12-02', '13:00:00', '15:00:00'),
(4, 3, 'Statistika', 'A', 'Statistika Dasar', 'Dr. Ni Luh Putri', '2026-12-03', '08:00:00', '10:00:00'),
(5, 1, 'Matematika', 'B', 'Analisis Real', 'Dr. Made Surya', '2026-12-03', '10:00:00', '12:00:00'),
(6, 5, 'Informatika', 'A', 'Pemrograman Dasar', 'Ir. Dedi Kurnia', '2026-12-04', '13:00:00', '15:00:00');

-- --------------------------------------------------------

--
-- Table structure for table `pengelola`
--

CREATE TABLE `pengelola` (
  `id_pengelola` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `no_telp` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pengelola`
--

INSERT INTO `pengelola` (`id_pengelola`, `nama`, `email`, `password`, `no_telp`) VALUES
(1, 'Bu Kadek', 'admin@moove.test', 'pengelola123', '081234567890'),
(2, 'Pak Wayan', 'wayan@moove.test', 'pengelola124', '081298765432');

-- --------------------------------------------------------

--
-- Table structure for table `pengguna`
--

CREATE TABLE `pengguna` (
  `id_user` int(11) NOT NULL,
  `nim` varchar(11) DEFAULT NULL,
  `nama` varchar(255) NOT NULL,
  `prodi` varchar(100) NOT NULL,
  `email` varchar(255) DEFAULT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pengguna`
--

INSERT INTO `pengguna` (`id_user`, `nim`, `nama`, `prodi`, `email`, `password`) VALUES
(1, '220123456', 'Lio', 'Matematika', 'lio@moove.test', 'user123'),
(2, '220123789', 'Sari Dewi', 'Statistika', 'sari@moove.test', 'user124'),
(3, '220123111', 'Budi Santoso', 'Informatika', 'budi@moove.test', 'user125'),
(4, '220124222', 'Ayu Lestari', 'Matematika', 'ayu@moove.test', 'user126'),
(5, '220124333', 'Rizky Pratama', 'Statistika', 'rizky@moove.test', 'user127');

-- --------------------------------------------------------

--
-- Table structure for table `persetujuan`
--

CREATE TABLE `persetujuan` (
  `id_persetujuan` int(11) NOT NULL,
  `id_reservasi` int(11) NOT NULL,
  `id_pengelola` int(11) NOT NULL,
  `status_persetujuan` enum('Disetujui','Ditolak') NOT NULL,
  `catatan` text DEFAULT NULL,
  `tanggal_persetujuan` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `persetujuan`
--

INSERT INTO `persetujuan` (`id_persetujuan`, `id_reservasi`, `id_pengelola`, `status_persetujuan`, `catatan`, `tanggal_persetujuan`) VALUES
(1, 2, 1, 'Disetujui', NULL, '2026-12-02 11:50:28'),
(2, 3, 1, 'Ditolak', 'Ruang dipakai kegiatan fakultas pada jam tersebut.', '2026-12-02 11:50:28'),
(3, 5, 2, 'Disetujui', 'Mohon ruang dirapikan setelah dipakai.', '2026-12-02 11:50:28');

-- --------------------------------------------------------

--
-- Table structure for table `reservasi`
--

CREATE TABLE `reservasi` (
  `id_reservasi` int(11) NOT NULL,
  `id_user` int(11) NOT NULL,
  `id_ruang` int(11) NOT NULL,
  `tanggal_penggunaan` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `keperluan` varchar(150) NOT NULL,
  `jumlah_peserta` int(11) NOT NULL,
  `tanggal_pengajuan` datetime NOT NULL DEFAULT current_timestamp(),
  `status_reservasi` enum('Menunggu','Disetujui','Ditolak') NOT NULL DEFAULT 'Menunggu'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `reservasi`
--

INSERT INTO `reservasi` (`id_reservasi`, `id_user`, `id_ruang`, `tanggal_penggunaan`, `jam_mulai`, `jam_selesai`, `keperluan`, `jumlah_peserta`, `tanggal_pengajuan`, `status_reservasi`) VALUES
(1, 1, 1, '2026-12-03', '13:00:00', '15:00:00', 'Pindah kelas', 25, '2026-12-02 11:50:28', 'Menunggu'),
(2, 2, 2, '2026-12-03', '10:00:00', '12:00:00', 'Diskusi kelompok', 8, '2026-12-02 11:50:28', 'Disetujui'),
(3, 3, 3, '2026-12-04', '13:00:00', '15:00:00', 'Seminar proposal', 30, '2026-12-02 11:50:28', 'Ditolak'),
(4, 1, 3, '2026-12-05', '08:00:00', '10:00:00', 'Kelas pengganti Statistika', 35, '2026-12-02 11:50:28', 'Menunggu'),
(5, 4, 1, '2026-12-04', '15:00:00', '17:00:00', 'Latihan presentasi', 20, '2026-12-02 11:50:28', 'Disetujui'),
(6, 2, 2, '2026-12-02', '13:00:00', '15:00:00', 'Belajar bersama', 10, '2026-12-02 11:50:28', 'Menunggu');

-- --------------------------------------------------------

--
-- Table structure for table `ruang`
--

CREATE TABLE `ruang` (
  `id_ruang` int(11) NOT NULL,
  `nama_ruang` varchar(255) NOT NULL,
  `gedung` varchar(255) NOT NULL,
  `kapasitas` int(11) NOT NULL,
  `fasilitas` varchar(255) NOT NULL,
  `status_ruang` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `ruang`
--

INSERT INTO `ruang` (`id_ruang`, `nama_ruang`, `gedung`, `kapasitas`, `fasilitas`, `status_ruang`) VALUES
(1, 'R.101', 'Gedung A', 40, 'Proyektor, AC, Papan tulis', 'Tersedia'),
(2, 'R.102', 'Gedung A', 30, 'Proyektor, AC', 'Tersedia'),
(3, 'R.103', 'Gedung B', 50, 'Proyektor, AC, Sound system', 'Tersedia'),
(4, 'R.104', 'Gedung B', 40, 'Proyektor', 'Tersedia'),
(5, 'R.105', 'Gedung C', 35, 'Proyektor, AC, Komputer', 'Tersedia'),
(6, 'R.106', 'Gedung C', 60, 'Proyektor, AC, Sound system', 'Tersedia'),
(7, 'R.107', 'Gedung D', 35, 'AC, TV', 'Maintenance');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `jadwal_kuliah`
--
ALTER TABLE `jadwal_kuliah`
  ADD PRIMARY KEY (`id_jadwal_kuliah`),
  ADD KEY `fk_jadwal_ruang` (`id_ruang`);

--
-- Indexes for table `pengelola`
--
ALTER TABLE `pengelola`
  ADD PRIMARY KEY (`id_pengelola`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `pengguna`
--
ALTER TABLE `pengguna`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `nim` (`nim`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `persetujuan`
--
ALTER TABLE `persetujuan`
  ADD PRIMARY KEY (`id_persetujuan`),
  ADD UNIQUE KEY `id_reservasi` (`id_reservasi`),
  ADD KEY `fk_persetujuan_pengelola` (`id_pengelola`);

--
-- Indexes for table `reservasi`
--
ALTER TABLE `reservasi`
  ADD PRIMARY KEY (`id_reservasi`),
  ADD KEY `fk_reservasi_user` (`id_user`),
  ADD KEY `fk_reservasi_ruang` (`id_ruang`);

--
-- Indexes for table `ruang`
--
ALTER TABLE `ruang`
  ADD PRIMARY KEY (`id_ruang`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `jadwal_kuliah`
--
ALTER TABLE `jadwal_kuliah`
  MODIFY `id_jadwal_kuliah` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `pengelola`
--
ALTER TABLE `pengelola`
  MODIFY `id_pengelola` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `pengguna`
--
ALTER TABLE `pengguna`
  MODIFY `id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `persetujuan`
--
ALTER TABLE `persetujuan`
  MODIFY `id_persetujuan` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `reservasi`
--
ALTER TABLE `reservasi`
  MODIFY `id_reservasi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `ruang`
--
ALTER TABLE `ruang`
  MODIFY `id_ruang` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `jadwal_kuliah`
--
ALTER TABLE `jadwal_kuliah`
  ADD CONSTRAINT `fk_jadwal_ruang` FOREIGN KEY (`id_ruang`) REFERENCES `ruang` (`id_ruang`) ON UPDATE CASCADE;

--
-- Constraints for table `persetujuan`
--
ALTER TABLE `persetujuan`
  ADD CONSTRAINT `fk_persetujuan_pengelola` FOREIGN KEY (`id_pengelola`) REFERENCES `pengelola` (`id_pengelola`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_persetujuan_reservasi` FOREIGN KEY (`id_reservasi`) REFERENCES `reservasi` (`id_reservasi`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `reservasi`
--
ALTER TABLE `reservasi`
  ADD CONSTRAINT `fk_reservasi_ruang` FOREIGN KEY (`id_ruang`) REFERENCES `ruang` (`id_ruang`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_reservasi_user` FOREIGN KEY (`id_user`) REFERENCES `pengguna` (`id_user`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
