-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 16-12-2025 a las 16:38:09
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
-- Base de datos: `db_gdl`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `corte_caja`
--

CREATE TABLE `corte_caja` (
  `ID_Corte` int(11) NOT NULL,
  `Fecha_Corte` datetime DEFAULT current_timestamp(),
  `Total_Ventas` decimal(10,2) NOT NULL,
  `Cantidad_Ventas` int(11) NOT NULL,
  `Fecha_Reporte` date NOT NULL,
  `Detalles` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `detalleventa`
--

CREATE TABLE `detalleventa` (
  `ID_Detalle` int(11) NOT NULL,
  `ID_Venta` varchar(15) NOT NULL,
  `ID_Producto` varchar(13) NOT NULL,
  `Cantidad` int(5) NOT NULL,
  `Fecha` date NOT NULL,
  `Hora` time NOT NULL,
  `Total` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `detalleventa`
--

INSERT INTO `detalleventa` (`ID_Detalle`, `ID_Venta`, `ID_Producto`, `Cantidad`, `Fecha`, `Hora`, `Total`) VALUES
(1, 'V1765850821', '978002', 2, '2025-12-15', '20:07:01', 300),
(2, 'V1765856609', '978002', 1, '2025-12-15', '21:43:29', 150),
(3, 'V1765856869', '978002', 1, '2025-12-15', '21:47:49', 150),
(4, 'V1765856925', '978002', 1, '2025-12-15', '21:48:45', 150),
(5, 'V1765857520', '978002', 1, '2025-12-15', '21:58:40', 150),
(6, 'V1765859606', '978002', 1, '2025-12-15', '22:33:26', 150),
(7, 'V1765895984', '978005', 1, '2025-12-16', '08:39:44', 50);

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
('INVGDL002', '2025-12-10', '978002', 5),
('INVGDL004', '2025-12-10', '978004', 20),
('INVGDL016', '2025-12-10', '978016', 5),
('INVGDL017', '2025-12-10', '978017', 12),
('INVGDL018', '2025-12-10', '978018', 9),
('INVGDL019', '2025-12-10', '978019', 6),
('INVGDL020', '2025-12-10', '978020', 11);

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
('978004', 'Mayonesa', 'Condimento', 'Mcorny', 'ED001', 18),
('978016', 'leche', 'lacteos', 'lala', 'ED001', 25),
('978017', 'Sobre de café ', 'Bebida', 'Nescafe', 'ED002', 10),
('978018', 'Papas sabritas', 'Consumibles ', 'Sabritas ', 'ED001', 14),
('978019', 'Pepsi', 'Bebida', 'Pepsi', 'ED002', 32),
('978020', 'Frijoles Peruanos', 'Cocina', 'Isadora', 'ED001', 23);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `venta`
--

CREATE TABLE `venta` (
  `ID_Venta` varchar(15) NOT NULL,
  `Monto_Total` int(5) NOT NULL,
  `ID_Cliente` varchar(15) NOT NULL,
  `ID_Empleado` varchar(15) NOT NULL,
  `Fecha` datetime DEFAULT current_timestamp(),
  `Origen` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `venta`
--

INSERT INTO `venta` (`ID_Venta`, `Monto_Total`, `ID_Cliente`, `ID_Empleado`, `Fecha`, `Origen`) VALUES
('V1765850821', 300, 'CLI001', 'EMP001', '2025-12-15 20:07:01', 'MTY'),
('V1765856609', 150, 'CLI001', 'EMP001', '2025-12-15 21:43:29', 'MTY'),
('V1765856869', 150, 'CLI001', 'EMP001', '2025-12-15 21:47:49', 'CDMX'),
('V1765856925', 150, 'CLI001', 'EMP001', '2025-12-15 21:48:45', 'GDL'),
('V1765857520', 150, 'CLI001', 'EMP001', '2025-12-15 21:58:40', 'CDMX'),
('V1765859606', 150, 'CLI001', 'EMP001', '2025-12-15 22:33:26', 'CDMX'),
('V1765895984', 50, 'CLI001', 'EMP001', '2025-12-16 08:39:44', 'CDMX');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `corte_caja`
--
ALTER TABLE `corte_caja`
  ADD PRIMARY KEY (`ID_Corte`);

--
-- Indices de la tabla `detalleventa`
--
ALTER TABLE `detalleventa`
  ADD PRIMARY KEY (`ID_Detalle`);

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

--
-- Indices de la tabla `venta`
--
ALTER TABLE `venta`
  ADD PRIMARY KEY (`ID_Venta`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `corte_caja`
--
ALTER TABLE `corte_caja`
  MODIFY `ID_Corte` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `detalleventa`
--
ALTER TABLE `detalleventa`
  MODIFY `ID_Detalle` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
