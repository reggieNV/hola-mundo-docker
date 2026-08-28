USE hola_mundo;

CREATE TABLE IF NOT EXISTS mensajes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mensaje VARCHAR(255) NOT NULL
);

INSERT INTO mensajes (mensaje)
VALUES ('¡Hola Mundo desde Docker y MySQL!');