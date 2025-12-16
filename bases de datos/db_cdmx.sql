-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 16-12-2025 a las 16:37:46
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `db_cdmx`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `inventario`
--

CREATE TABLE `inventario` (
  `ID_Inventario` varchar(15) NOT NULL,
  `Fecha_Actu` date NOT NULL,
  `ID_Producto` varchar(13) NOT NULL,
  `Stock_Disponible` int(5) NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `inventario`
--

INSERT INTO `inventario` (`ID_Inventario`, `Fecha_Actu`, `ID_Producto`, `Stock_Disponible`) VALUES
('INVCDX002', '2025-12-10', '978002', 0),
('INVCDX005', '2025-12-10', '978005', 4),
('INVCDX010', '2025-12-10', '978010', 6),
('INVCDX011', '2025-12-10', '978011', 10),
('INVCDX012', '2025-12-10', '978012', 14),
('INVCDX013', '2025-12-10', '978013', 8),
('INVCDX014', '2025-12-10', '978014', 4),
('INVCDX015', '2025-12-10', '978015', 7);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `producto`
--

CREATE TABLE `producto` (
  `ID_Producto` varchar(13) NOT NULL,
  `Nombre` varchar(50) NOT NULL,
  `Categoria` varchar(30) NOT NULL,
  `Marca` varchar(50) NOT NULL,
  `ID_Proveedor` varchar(30) NOT NULL,
  `Precio` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `producto`
--

INSERT INTO `producto` (`ID_Producto`, `Nombre`, `Categoria`, `Marca`, `ID_Proveedor`, `Precio`) VALUES
('978002', 'COCA COLA', 'ELECTRONICA', 'LA MEJOR', 'ED001', 30),
('978005', 'aceite', 'abarrotes', 'reyna', 'ED002', 50),
('978010', 'azucar', 'complemento', 'morena', 'ED001', 20),
('978011', 'Trapeador', 'Hogar', 'ousen', 'ED002', 280),
('978012', 'Chiles jalapeños', 'Cocina', 'Costeña', 'ED001', 70),
('978013', 'Chococrispis', 'Cocina', 'Nestle', 'ED002', 130),
('978014', 'Six tecate', 'Bebida Alcoholica', 'tecate', 'ED001', 180),
('978015', 'Pinol', 'Limpieza', 'Pinol', 'ED002', 80);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `inventario`
--
ALTER TABLE `inventario`
  ADD PRIMARY KEY (`ID_Inventario`);

--
-- Indices de la tabla `producto`
--
ALTER TABLE `producto`
  ADD PRIMARY KEY (`ID_Producto`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
