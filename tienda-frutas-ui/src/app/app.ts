import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { FrutaService } from './fruta.service';
import { Fruta } from './fruta.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements OnInit {
  private frutaService = inject(FrutaService);

  frutas: Fruta[] = [];
  frutaForm: Fruta = this.resetForm();
  editandoId: string | null = null;
  mensajeError: string = '';

  ngOnInit(): void {
    this.cargarFrutas();
  }

  resetForm(): Fruta {
    return {
      nombre: '',
      categoria: 'Tropical',
      precio_kg: 0,
      stock_kg: 0,
      origen: 'Nacional'
    };
  }

  cargarFrutas(): void {
    this.frutaService.obtenerFrutas().subscribe({
      next: (data) => {
        this.frutas = data;
        this.mensajeError = '';
      },
      error: (err) => {
        this.mensajeError = 'Error al conectar con el backend Python (FastAPI). Verifica que esté corriendo en el puerto 8000.';
        console.error(err);
      }
    });
  }

  guardarFruta(): void {
    if (!this.frutaForm.nombre || this.frutaForm.precio_kg <= 0) {
      alert('Por favor ingresa un nombre válido y un precio mayor a 0.');
      return;
    }

    if (this.editandoId) {
      this.frutaService.actualizarFruta(this.editandoId, this.frutaForm).subscribe({
        next: () => {
          this.cargarFrutas();
          this.cancelarEdicion();
        },
        error: (err) => console.error('Error al actualizar:', err)
      });
    } else {
      this.frutaService.crearFruta(this.frutaForm).subscribe({
        next: () => {
          this.cargarFrutas();
          this.frutaForm = this.resetForm();
        },
        error: (err) => console.error('Error al crear:', err)
      });
    }
  }

  editarFruta(fruta: Fruta): void {
    this.editandoId = fruta.id || null;
    this.frutaForm = { ...fruta };
  }

  cancelarEdicion(): void {
    this.editandoId = null;
    this.frutaForm = this.resetForm();
  }

  eliminarFruta(id?: string): void {
    if (!id) return;
    if (confirm('¿Seguro que deseas eliminar esta fruta del inventario?')) {
      this.frutaService.eliminarFruta(id).subscribe({
        next: () => this.cargarFrutas(),
        error: (err) => console.error('Error al eliminar:', err)
      });
    }
  }
}