package es.ies.incidencias;

import javafx.collections.FXCollections;
import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.geometry.Insets;
import javafx.scene.Parent;
import javafx.scene.control.Alert;
import javafx.scene.control.Button;
import javafx.scene.control.ButtonType;
import javafx.scene.control.ComboBox;
import javafx.scene.control.Label;
import javafx.scene.control.RadioButton;
import javafx.scene.control.TextArea;
import javafx.scene.control.TextField;
import javafx.scene.control.ToggleGroup;
import javafx.scene.layout.HBox;
import javafx.scene.layout.VBox;
import javafx.stage.Stage;

import java.io.IOException;
import java.text.MessageFormat;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.ResourceBundle;

public class IncidenciasController {

    // Registro sencillo para conservar incidencias al cambiar de idioma
    private static class IncidenciaItem {
        final String hora;
        final String equipo;
        final int indiceCategoria;
        final int nivelUrgencia; // 0 = baja, 1 = media, 2 = alta
        final String descripcion;

        IncidenciaItem(String hora, String equipo, int indiceCategoria, int nivelUrgencia, String descripcion) {
            this.hora = hora;
            this.equipo = equipo;
            this.indiceCategoria = indiceCategoria;
            this.nivelUrgencia = nivelUrgencia;
            this.descripcion = descripcion;
        }
    }

    private static final List<IncidenciaItem> incidenciasGuardadas = new ArrayList<>();

    // Inyectado automaticamente por FXMLLoader si se pasa el ResourceBundle
    @FXML
    private ResourceBundle resources;

    @FXML
    private ToggleGroup grupoUrgencia;

    @FXML
    private Label lblContador;

    @FXML
    private TextField txtEquipo;

    @FXML
    private ComboBox<String> cmbCategoria;

    @FXML
    private RadioButton rbBaja;

    @FXML
    private RadioButton rbMedia;

    @FXML
    private RadioButton rbAlta;

    @FXML
    private TextArea txtDescripcion;

    @FXML
    private VBox vboxIncidencias;

    // Inicializa categorias, seleccion por defecto y tarjetas existentes
    @FXML
    public void initialize() {
        cargarCategorias();
        cmbCategoria.getSelectionModel().selectFirst();
        rbBaja.setSelected(true);
        repintarIncidencias();
    }

    // Carga las opciones del ComboBox segun el idioma activo
    private void cargarCategorias() {
        cmbCategoria.setItems(FXCollections.observableArrayList(
                resources.getString("cat.hardware"),
                resources.getString("cat.software"),
                resources.getString("cat.red")
        ));
    }

    // Valida los campos y guarda una incidencia nueva
    @FXML
    private void registrarIncidencia() {
        String equipo = txtEquipo.getText().trim();
        String descripcion = txtDescripcion.getText().trim();

        if (equipo.isEmpty() || descripcion.isEmpty()) {
            Alert alerta = new Alert(Alert.AlertType.WARNING);
            alerta.setTitle(resources.getString("alerta.aviso.titulo"));
            alerta.setHeaderText(resources.getString("alerta.aviso.cabecera"));
            alerta.setContentText(resources.getString("alerta.aviso.texto"));
            alerta.showAndWait();
            return;
        }

        int indiceCategoria = cmbCategoria.getSelectionModel().getSelectedIndex();
        if (indiceCategoria < 0) {
            indiceCategoria = 0;
        }

        int nivelUrgencia = 0;
        if (rbAlta.isSelected()) {
            nivelUrgencia = 2;
        } else if (rbMedia.isSelected()) {
            nivelUrgencia = 1;
        }

        String hora = LocalTime.now().toString().substring(0, 5);
        IncidenciaItem item = new IncidenciaItem(hora, equipo, indiceCategoria, nivelUrgencia, descripcion);
        incidenciasGuardadas.add(item);

        repintarIncidencias();
        limpiarFormulario();
    }

    // Reconstruye las tarjetas visuales de la lista inferior
    private void repintarIncidencias() {
        vboxIncidencias.getChildren().clear();

        List<String> categorias = cmbCategoria.getItems();

        for (IncidenciaItem item : incidenciasGuardadas) {
            String nombreCategoria = (item.indiceCategoria >= 0 && item.indiceCategoria < categorias.size())
                    ? categorias.get(item.indiceCategoria)
                    : "";

            String textoUrgencia;
            String estiloTarjeta;

            if (item.nivelUrgencia == 2) {
                textoUrgencia = resources.getString("rb.alta");
                estiloTarjeta = "-fx-background-color: #f8d7da; -fx-border-color: #dc3545;";
            } else if (item.nivelUrgencia == 1) {
                textoUrgencia = resources.getString("rb.media");
                estiloTarjeta = "-fx-background-color: #fff3cd; -fx-border-color: #ffc107;";
            } else {
                textoUrgencia = resources.getString("rb.baja");
                estiloTarjeta = "-fx-background-color: #d4edda; -fx-border-color: #28a745;";
            }

            HBox tarjeta = new HBox(15.0);
            tarjeta.setPadding(new Insets(10.0));
            tarjeta.setStyle(estiloTarjeta);

            String textoTarjeta = MessageFormat.format(
                    resources.getString("card.formato"),
                    item.hora,
                    item.equipo,
                    nombreCategoria,
                    resources.getString("card.urgencia"),
                    textoUrgencia,
                    item.descripcion
            );

            Label lblDatos = new Label(textoTarjeta);
            lblDatos.setPrefWidth(620.0);
            lblDatos.setWrapText(true);

            Button btnResolver = new Button(resources.getString("btn.resolver"));
            btnResolver.setOnAction(e -> {
                incidenciasGuardadas.remove(item);
                repintarIncidencias();
            });

            tarjeta.getChildren().addAll(lblDatos, btnResolver);
            vboxIncidencias.getChildren().add(tarjeta);
        }

        actualizarContador();
    }

    // Restaura los valores por defecto del formulario
    @FXML
    private void limpiarFormulario() {
        txtEquipo.clear();
        txtDescripcion.clear();
        cmbCategoria.getSelectionModel().selectFirst();
        rbBaja.setSelected(true);
    }

    // Pide confirmacion y elimina todas las incidencias abiertas
    @FXML
    private void resolverTodas() {
        if (incidenciasGuardadas.isEmpty()) {
            return;
        }

        Alert alerta = new Alert(Alert.AlertType.CONFIRMATION);
        alerta.setTitle(resources.getString("alerta.confirmar.titulo"));
        alerta.setHeaderText(resources.getString("alerta.confirmar.cabecera"));
        alerta.setContentText(resources.getString("alerta.confirmar.texto"));

        if (alerta.showAndWait().orElse(ButtonType.CANCEL) == ButtonType.OK) {
            incidenciasGuardadas.clear();
            repintarIncidencias();
        }
    }

    // Actualiza el contador de incidencias abiertas
    private void actualizarContador() {
        String patron = resources.getString("lbl.contador");
        lblContador.setText(MessageFormat.format(patron, incidenciasGuardadas.size()));
    }

    // Cambia el idioma de la aplicacion a espanol
    @FXML
    private void cambiarAEspanol() {
        recargarIdioma(Locale.of("es"));
    }

    // Cambia el idioma de la aplicacion a ingles
    @FXML
    private void cambiarAIngles() {
        recargarIdioma(Locale.of("en"));
    }

    // Cierra la aplicacion desde el menu Archivo
    @FXML
    private void salir() {
        Stage stage = (Stage) lblContador.getScene().getWindow();
        stage.close();
    }

    // Recarga la raiz de la escena con el nuevo ResourceBundle sin perder los datos
    private void recargarIdioma(Locale nuevoLocale) {
        try {
            String rutaBundle = getClass().getPackageName() + ".mensajes";
            ResourceBundle bundle = ResourceBundle.getBundle(rutaBundle, nuevoLocale);

            FXMLLoader loader = new FXMLLoader(getClass().getResource("vista_incidencias.fxml"), bundle);
            Parent nuevaRaiz = loader.load();

            Stage stage = (Stage) lblContador.getScene().getWindow();
            stage.setTitle(bundle.getString("app.titulo"));
            stage.getScene().setRoot(nuevaRaiz);
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}