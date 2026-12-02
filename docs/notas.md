# Notas Importantes

Crear un entorno virtual

```
python -m venv .venv
```

Activar un entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```


# Diferecncias entre cargas

- **FULL**: El archivo contiene el estado completo que debe reemplazar a las tablas: podemos vaciar y volver a insertar

- **APPEND**: Se reciben registros adicionales: no se borran los existentes,
pero se debe definir que hacer con los duplicados si llega de nuevo el mismo archivo

- **INCREMENTAL**: Tambien considera Notificaciones de ventas existentes


SELECT * FROM raw.ventas
WHERE venta_id='1016' AND linea_id='2';

SELECT * FROM raw.ventas_problemas;

insert INTO raw.ventas(
	source_row_number,estado_calidad, venta_id, linea_id, fecha, cliente_id, producto_id,sucursal_id, cantidad, precio_unitario, descuento_pct)
VALUES (19,'APTO','1016','2','2026-09-08','1','102','1',2,350.00,0)
ON CONFLICT (venta_id, linea_id)
DO NOTHING

ALTER TABLE raw.ventas_problemas
ADD COLUMN archivo_origen TEXT

UPDATE raw.ventas_problemas
SET archivo_origen = 'ventas.csv'
WHERE archivo_origen IS NULL

ALTER TABLE raw.ventas_problemas
ADD COLUMN hash_archivo CHAR(64)

UPDATE raw.ventas_problemas
SET hash_archivo = '5b4c753290accf7c8326f9e0e4b10e9e59db4faf1923a7c5b7af8c6b7a327c28'
WHERE archivo_origen = 'ventas.csv'
AND hash_archivo IS NULL;

ALTER TABLE raw.ventas_problemas
ALTER COLUMN hash_archivo SET NOT NULL;

ALTER TABLE raw.ventas_problemas
ADD CONSTRAINT uq_ventas_problemas_archivo_fila
UNIQUE (hash_archivo, source_row_number);


# Carga Incremental 

## Queries de Prueba iniciales

```sql

SELECT venta_id, linea_id, cantidad, precio_unitario, descuento_pct
FROM raw.ventas
WHERE venta_id IN ('2002', '2006')
ORDER BY venta_id, linea_id;

BEGIN;

INSERT INTO raw.ventas (
	source_row_number,
	estado_calidad,
	venta_id,
	linea_id,
	fecha,
	cantidad,
	precio_unitario,
	descuento_pct
)
VALUES (1,'APTO','2002','1','2026-09-08',2,1200.00,5)
ON CONFLICT (venta_id,linea_id)
DO UPDATE SET 
	cantidad =	EXCLUDED.cantidad,
	precio_unitario = EXCLUDED.precio_unitario,
	descuento_pct = EXCLUDED.descuento_pct
WHERE ROW (
	raw.ventas.cantidad,
	raw.ventas.precio_unitario,
	raw.ventas.descuento_pct
) IS DISTINCT FROM ROW (
	EXCLUDED.cantidad,
	EXCLUDED.precio_unitario,
	EXCLUDED.descuento_pct
)
RETURNING venta_id,linea_id,cantidad,precio_unitario,descuento_pct;

SELECT venta_id,linea_id,cantidad
FROM raw.ventas
WHERE venta_id = '2002'


ROLLBACK

SELECT
    ROW(1, 1200.00) IS DISTINCT FROM ROW(2, 1200.00) AS diferentes,
    ROW(2, 1200.00) IS DISTINCT FROM ROW(2, 1200.00) AS iguales,
    ROW(NULL, 5) IS DISTINCT FROM ROW(3, 5) AS nulo_vs_valor;
	
begin
UPDATE raw.ventas
SET cantidad = 2
WHERE venta_id = '2002'
  AND linea_id = '1'
  AND cantidad IS DISTINCT FROM 2
RETURNING venta_id, linea_id, cantidad;

ROLLBACK

BEGIN;

INSERT INTO raw.ventas (
    source_row_number, estado_calidad, venta_id, linea_id, fecha,
    cliente_id, producto_id, sucursal_id, cantidad,
    precio_unitario, descuento_pct
)
VALUES (
    1, 'APTO', '2007', '1', '2026-09-10',
    '3', '103', '1', 2, 750.00, 0
)
ON CONFLICT (venta_id, linea_id)
DO NOTHING
RETURNING venta_id, linea_id, cantidad, precio_unitario;

SELECT venta_id, linea_id, cantidad
FROM raw.ventas
WHERE venta_id = '2007' AND linea_id = '1';

ROLLBACK;

```