import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Fruta } from './fruta.model';

@Injectable({
  providedIn: 'root'
})
export class FrutaService {
  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000/api/frutas';

  obtenerFrutas(): Observable<Fruta[]> {
    return this.http.get<Fruta[]>(this.apiUrl);
  }

  crearFruta(fruta: Fruta): Observable<Fruta> {
    return this.http.post<Fruta>(this.apiUrl, fruta);
  }

  actualizarFruta(id: string, fruta: Partial<Fruta>): Observable<Fruta> {
    return this.http.put<Fruta>(`${this.apiUrl}/${id}`, fruta);
  }

  eliminarFruta(id: string): Observable<any> {
    return this.http.delete(`${this.apiUrl}/${id}`);
  }
}
