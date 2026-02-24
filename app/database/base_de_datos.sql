CREATE DATABASE biblioteca_bd;
USE biblioteca_bd;

DROP TABLE IF EXISTS prestamo;
DROP TABLE IF EXISTS libro;
DROP TABLE IF EXISTS bibliotecario;
DROP TABLE IF EXISTS alumno;

CREATE TABLE alumno(
id_alumno INT NOT NULL AUTO_INCREMENT,
nombre VARCHAR(30) NOT NULL,
grupo VARCHAR(5) NOT NULL,
correo VARCHAR(200),
celular VARCHAR(16) NOT NULL,
PRIMARY KEY (id_alumno)
);

CREATE TABLE bibliotecario(
id_bibliotecario INT NOT NULL AUTO_INCREMENT,
nombre VARCHAR(30) NOT NULL,
turno VARCHAR(20) NOT NULL,
usuario VARCHAR(50),
correo VARCHAR(200),
PRIMARY KEY (id_bibliotecario)
);

CREATE TABLE libro(
ISBN VARCHAR(20) NOT NULL,
titulo VARCHAR(100) NOT NULL,
autor VARCHAR(100) NOT NULL,
editorial VARCHAR(200),
anio_pub DATE,
PRIMARY KEY(ISBN)
);

CREATE TABLE prestamo(
id_prestamo INT NOT NULL AUTO_INCREMENT,
ISBN VARCHAR(20) NOT NULL,
id_bibliotecario INT NOT NULL,
id_alumno INT NOT NULL,
fecha_prestamo DATE NOT NULL,
fecha_devolucion DATE NOT NULL,
fecha_devolucion_real DATE,
multa ENUM('SI','NO') DEFAULT 'NO',
estado ENUM('ACTIVO','BLOQUEADO') DEFAULT 'ACTIVO',
PRIMARY KEY (id_prestamo),
FOREIGN KEY (ISBN) REFERENCES libro(ISBN),
FOREIGN KEY (id_bibliotecario) REFERENCES bibliotecario(id_bibliotecario),
FOREIGN KEY (id_alumno) REFERENCES alumno(id_alumno)
);
CREATE INDEX idx_prestamo_isbn ON prestamo(ISBN);
CREATE INDEX idx_prestamo_bibliotecario ON prestamo(id_bibliotecario);
CREATE INDEX idx_prestamo_alumno ON prestamo(id_alumno);