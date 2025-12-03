import "./App.css";
import "bootstrap/dist/css/bootstrap.min.css";
import { useEffect, useState } from "react";
import { Container, Row, Col, Button, Stack, Form } from "react-bootstrap";

function App() {
  const [nombre, setNombre] = useState("");
  const [correo, setCorreo] = useState("");
  const [edad, setEdad] = useState("");
  const [usuarios, setUsuarios] = useState([]);

  const fetchUsuarios = async () => {
    try {
      const res = await fetch("http://localhost:5000/usuarios");
      if (!res.ok) {
        throw new Error("Error al obtener usuarios");
      }
      const data = await res.json();
      setUsuarios(data);
    } catch (error) {
      console.error("Error:", error);
    }
  };

  useEffect(() => {
    fetchUsuarios();
  }, []);

  const handleSubtmi = async (e) => {
    e.preventDefault();

    try {
      const res = await fetch("http://localhost:5000/usuarios", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nombre, correo, edad: parseInt(edad) }),
      });

      if (!res.ok) {
        const error = await res.json();
        alert(`Error: ${error.detail}`);
        return;
      }

      setNombre("");
      setCorreo("");
      setEdad("");

      fetchUsuarios();
    } catch (err) {
      console.error("Error en la petición:", err);
      alert("No se pudo registrar el usuario. Revisa la consola.");
    }
  };

  return (
    <>
      <h1>Prueba Tecnica</h1>

      <section>
        {" "}
        <div>
          <h3>Registro</h3>
          <Form onSubmit={handleSubtmi}>
            <Form.Group className="mb-3" controlId="formNombre">
              <Form.Label>Nombre</Form.Label>
              <Form.Control
                type="text"
                maxLength={20}
                minLength={3}
                placeholder="Ingrese su nombre"
                value={nombre}
                onChange={(e) => setNombre(e.target.value)}
              />
            </Form.Group>

            <Form.Group className="mb-3" controlId="formCorreo">
              <Form.Label>Correo</Form.Label>
              <Form.Control
                type="email"
                placeholder="Ingrese su correo"
                value={correo}
                onChange={(e) => setCorreo(e.target.value)}
              />
            </Form.Group>

            <Form.Group className="mb-3" controlId="formEdad">
              <Form.Label>Edad</Form.Label>
              <Form.Control
                type="number"
                min={1}
                max={120}
                placeholder="Ingrese su edad"
                value={edad}
                onChange={(e) => setEdad(e.target.value)}
              />
            </Form.Group>

            <Button variant="primary" type="submit">
              Enviar
            </Button>
          </Form>
        </div>{" "}
        <div>
          <section>
            <h3>Listado</h3>
            <ul>
              {usuarios.map((item) => (
                <li key={item.id || item.nombre}>{item.nombre}</li>
              ))}
            </ul>
          </section>
        </div>
        <br />
      </section>
    </>
  );
}

export default App;
