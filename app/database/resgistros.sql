INSERT INTO alumno (nombre, grupo, correo, celular) VALUES
('Juan Pérez','3A','juan@mail.com','4491111111'),
('María López','3B','maria@mail.com','4492222222'),
('Mariana SÁnchez','4B','marianita@mail.com','4498804571'),
('Isabel Acero', '4A','aceroisa@mail.com', '4492888971'),
('Miguel Landeros', '1A','landeros@mail.com', '445214875'),
('Pablo Bernal', '2D','bernalp@mail.com', '4496521478'),
('Xochitl Gálvez', '5A','xochigl@mail.com', '4493215478'),
('Alejandra Yadira', '8C','yadiraj@mail.com', '4491504879'),
('Miguel Díaz', '8A','diazm@mail.com', '4492550140'),
('David Torres', '62','torresda@mail.com', '4493001245');

INSERT INTO bibliotecario (nombre, turno, usuario, correo) VALUES
('Carlos Gómez','Matutino','cgomez','carlos@mail.com'),
('Erica Menendez','Matutino','emenen','menderica@mail.com'),
('Diana Esparza','Matutino','desparza','esprzad@mail.com'),
('Ivan Mendoza','Vespertino','imendoza','ivanmndz@mail.com'),
('Ramón Vázquez','Matutino','rvazquez','vazquez@mail.com'),
('Teresa Bueno','Vespertino','tbueno','terebueno@mail.com'),
('Sara Cornejo','Vespertino','scornejo','cornejos@mail.com'),
('Vanessa Colores','Vespertino','vcolores','vanelores@mail.com'),
('Sindy Martin del Campo','Matutino','smcampo','martincampo@mail.com'),
('Vania Suárez','Vespertino','vsuarez','vasuarez@mail.com');

INSERT IGNORE INTO libro (ISBN, titulo, autor, editorial, anio_pub) VALUES
('9781234567890','Bases de Datos','Elmasri','Pearson','2018-01-01'),
('7895535565140','Circuitos Eléctricos','Hector N.','Pearson','2004-01-04'),
('7656515165111','Programación Básica','Jorge L.','Springer','1975-02-17'),
('5479865165135','Fundamentos de Investigación','Cassandra T.','Pearson','2024-05-14'),
('4461497987574','Probabilidad y Estadística II','Eduardo M.','Elsevier','2000-05-22'),
('1641871981656','Cálculo Diferencial','Raúl P.','Elsevier','2001-12-31'),
('5146164662779','Cálculo Integral','Alejandra S.','Elsevier','1995-10-07'),
('6272674262865','Física Cuántica','Manuel R.','Pearson','1982-08-15'),
('3164645876723','Lengua','Cristina G.','Pearson','2020-04-22'),
('9789876543210','Programación','Deitel','McGraw-Hill','2020-01-01');

INSERT IGNORE INTO prestamo
(ISBN, id_bibliotecario, id_alumno, fecha_prestamo,
fecha_devolucion, fecha_devolucion_real) VALUES
('9781234567890', 1, 1, '2025-02-01', '2025-02-08', NULL),
('7895535565140', 2, 2, '2025-04-02', '2025-04-05', NULL),
('9789876543210', 2, 2, '2025-02-02', '2025-02-09', '2025-02-09'),
('7656515165111', 3, 3, '2025-03-10', '2025-03-17', NULL),
('5479865165135', 1, 4, '2025-01-15', '2025-01-22', '2025-01-22'),
('4461497987574', 4, 5, '2025-04-01', '2025-04-08', NULL),
('1641871981656', 3, 6, '2025-02-20', '2025-02-27', NULL),
('5146164662779', 2, 7, '2025-01-25', '2025-02-01', '2025-02-01'),
('6272674262865', 1, 8, '2025-03-05', '2025-03-12', NULL),
('3164645876723', 4, 9, '2025-02-28', '2025-03-07', NULL);