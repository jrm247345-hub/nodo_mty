-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 16-12-2025 a las 16:37:51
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
-- Base de datos: `db_mty`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `cliente`
--

CREATE TABLE `cliente` (
  `ID_Cliente` varchar(15) NOT NULL,
  `Nombre` varchar(50) NOT NULL,
  `Direccion` varchar(50) NOT NULL,
  `Telefono` varchar(15) NOT NULL,
  `Email` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `cliente`
--

INSERT INTO `cliente` (`ID_Cliente`, `Nombre`, `Direccion`, `Telefono`, `Email`) VALUES
('CLI001', 'Juan Perez', 'Av. Norte 11', '5551001001', 'juan.p@mail.com'),
('CLI002', 'María López', 'Av. Sur 22', '5551001002', 'maria.l@mail.com');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `directorio`
--

CREATE TABLE `directorio` (
  `ID_Nodo` varchar(15) NOT NULL,
  `Nombre` varchar(30) NOT NULL,
  `URL_API` varchar(100) NOT NULL,
  `Puerto_API` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `directorio`
--

INSERT INTO `directorio` (`ID_Nodo`, `Nombre`, `URL_API`, `Puerto_API`) VALUES
('CDMX', 'Ciudad de Mexico Remota', 'https://immersible-minta-noncompoundable.ngrok-free.dev', 443),
('GDL', 'Guadalajara Remota', 'https://woesome-coleen-nondidactically.ngrok-free.dev', 443),
('MTY', 'Monterrey Local', 'https://lillia-uncoaxing-humourlessly.ngrok-free.dev ', 443);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleado`
--

CREATE TABLE `empleado` (
  `ID_Empleado` varchar(15) NOT NULL,
  `Nombre` varchar(50) NOT NULL,
  `Puesto` varchar(30) NOT NULL,
  `Direccion` varchar(50) NOT NULL,
  `Telefono` varchar(15) NOT NULL,
  `Email` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `empleado`
--

INSERT INTO `empleado` (`ID_Empleado`, `Nombre`, `Puesto`, `Direccion`, `Telefono`, `Email`) VALUES
('EMP001', 'Ana Torres', 'Cajero', 'Calle 1 #10', '5550001111', 'ana.t@tienda.com'),
('EMP002', 'Luis Méndez', 'Vendedor', 'Calle 2 #20', '5550002222', 'luis.m@tienda.com');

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
('INVM001', '2025-12-10', '978001', 10),
('INVM002', '2025-12-10', '978002', 9),
('INVM003', '2025-12-10', '978003', 8),
('INVM004', '2025-12-10', '978004', 15),
('INVM005', '2025-12-10', '978005', 12),
('INVM006', '2025-12-10', '978006', 7),
('INVM007', '2025-12-10', '978007', 3),
('INVM008', '2025-12-10', '978008', 9),
('INVM009', '2025-12-10', '978009', 11);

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
('978001', 'agua', 'jugos', 'bonafon', 'ED001', 20),
('978002', 'COCA COLA', 'ELECTRONICA', 'LA MEJOR', 'ED001', 30),
('978003', 'pepsi', 'jugos ', 'pepsi', 'ED001', 27),
('978004', 'salsa', 'abarrotes', 'costeña', 'ED001', 18),
('978005', 'aceite', 'abarrotes', 'reyna', 'ED002', 50),
('978006', 'chiles', 'abarrotes', 'costeña', 'ED001', 20),
('978007', 'frijol', 'abarrotes', 'costeña', 'ED001', 30),
('978008', 'papel higienico', 'higiene', 'vogue', 'ED002', 50),
('978009', 'atun', 'abarrotes', 'costeña', 'ED001', 20);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `ID_Usuario` varchar(50) NOT NULL,
  `Nombre` varchar(50) NOT NULL,
  `Contraseña` varchar(20) NOT NULL,
  `Rol` varchar(30) NOT NULL,
  `ID_Empleado` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`ID_Usuario`, `Nombre`, `Contraseña`, `Rol`, `ID_Empleado`) VALUES
('ana.t', 'Ana Torres', '123', 'Cajero', 'EMP001');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `cliente`
--
ALTER TABLE `cliente`
  ADD PRIMARY KEY (`ID_Cliente`);

--
-- Indices de la tabla `directorio`
--
ALTER TABLE `directorio`
  ADD PRIMARY KEY (`ID_Nodo`);

--
-- Indices de la tabla `empleado`
--
ALTER TABLE `empleado`
  ADD PRIMARY KEY (`ID_Empleado`);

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
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`ID_Usuario`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
