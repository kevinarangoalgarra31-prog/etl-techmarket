CREATE DATABASE python;
USE python;

CREATE TABLE ventas (
    id_venta INT,
    fecha VARCHAR(20),
    cliente VARCHAR(100),
    producto_id INT,
    cantidad INT,
    valor_total VARCHAR(20),
    ciudad VARCHAR(50)
);

INSERT INTO ventas VALUES
(1, '2024-01-15', 'Juan Perez', 1, 1, '1499.99', 'Bogotá'),
(2, '2024/01/15', 'JUAN  perez', 2, 1, '1500', 'Bogota'),
(3, '15-02-2024', 'Maria Gomez', 3, 2, '1199.8', 'medellin'),
(4, '2024-02-17', 'maria gomez ', 4, 1, '600', 'Medellín'),
(5, '2024-03-02', 'Pedro Ruiz', 5, 1, '3200', 'Cali'),
(6, '2024-3-2', 'pedro ruiz', 6, 1, '0', 'Ca li'),
(7, '2024-04-10', 'LUIS SOTO', 7, 1, '120', 'Bogta'),
(8, '2024-04-10', 'luis  soto', 8, 1, '119.99', 'Bogotá'),
(9, '2024-05-01', 'Andrea Rios', 9, 2, '90', 'Barranquilla'),
(10, '2024-5-1', 'andre rios', 10, 1, '-10', 'Barranqulla'),
(11, '2024-06-22', 'Carlos Mesa', 11, 1, '89.5', 'bucaramanga'),
(12, '2024/06/22', 'carlos  mesa', 12, 1, '89.49', 'Bucaramnaga'),
(13, '2024-07-05', 'Diana Lopez', 13, 1, '300', 'Bogota'),
(14, '2024-7-6', 'diana LOPez', 14, 1, '299.99', 'Bogotá'),
(15, '2024-08-10', 'Felipe Nieto', 15, 1, '800', 'Medellin'),
(16, '2024-8-11', 'felipe  nieto', 16, 1, NULL, 'Medllin'),
(17, '2024-09-03', 'Camila Torres', 17, 1, '1100', 'Cali'),
(18, '2024/09/03', 'camila  torres', 18, 1, '1099.9', 'Cali'),
(19, '2024-10-19', 'Jorge Silva', 19, 2, '1400', 'Barranquilla'),
(20, '2024-10-19', 'Jorge s', 20, 1, '699.99', 'Baranquilla'),
(21, '2024-11-02', 'Ana Vélez', 21, 1, '250', 'Bogota'),
(22, '2024-11-3', 'ana  velez', 22, 1, '249.99', 'Bogotá'),
(23, '2024-12-18', 'Sandra Pico', 23, 1, '1500', 'Medellin'),
(24, '2024-12-18', 'sandra  p', 24, 1, '1400', 'Medellín'),
(25, '2024-12-28', 'Diego Cárdenas', 25, 1, '2000', 'Cali'),
(26, '2024-12-28', 'diego c', 26, 1, '1999.9', 'CaLi'),
(27, '2024-12-30', 'Laura Mora', 27, 1, '350', 'Bogotá'),
(28, '2024-12-30', 'laura  M', 28, 1, '349.99', 'Bogoota'),
(29, '2024-12-31', 'Kevin Arango', 29, 1, '500', 'Medellin'),
(30, '2024-31-12', 'k.arango', 30, 1, '499.9', 'Medelin');

SELECT * FROM python.ventas;
