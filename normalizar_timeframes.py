import sqlite3

def normalizar_timeframe(tf):
    """Normaliza cualquier variación de timeframe a formato estándar"""
    if not tf or tf == 'Unknown':
        return tf
    
    # Convertir a mayúsculas
    tf_upper = tf.upper()
    
    # Mapa de normalizaciones
    normalizaciones = {
        '15M': '15M', 'M15': '15M', '15m': '15M', 'm15': '15M',
        '30M': '30M', 'M30': '30M', '30m': '30M', 'm30': '30M',
        '5M': '5M', 'M5': '5M', '5m': '5M', 'm5': '5M',
        '1M': '1M', 'M1': '1M', '1m': '1M', 'm1': '1M',
        '1H': '1H', 'H1': '1H', '1h': '1H', 'h1': '1H',
        '2H': '2H', 'H2': '2H', '2h': '2H', 'h2': '2H',
        '4H': '4H', 'H4': '4H', '4h': '4H', 'h4': '4H',
        '6H': '6H', 'H6': '6H', '6h': '6H', 'h6': '6H',
        '8H': '8H', 'H8': '8H', '8h': '8H', 'h8': '8H',
        '12H': '12H', 'H12': '12H', '12h': '12H', 'h12': '12H',
        '1D': '1D', 'D1': '1D', '1d': '1D', 'd1': '1D',
        'W1': 'W1', '1W': 'W1', 'w1': 'W1', '1w': 'W1',
        'MN': 'MN', 'MN1': 'MN', 'mn': 'MN'
    }
    
    return normalizaciones.get(tf_upper, tf)

def actualizar_bd():
    """Actualiza todos los timeframes en la BD"""
    conn = sqlite3.connect('trading_data.db')
    c = conn.cursor()
    
    # Obtener todos los timeframes únicos
    c.execute('SELECT DISTINCT timeframe FROM trades WHERE timeframe IS NOT NULL')
    timeframes = [row[0] for row in c.fetchall()]
    
    print(f"📊 Timeframes encontrados: {timeframes}")
    
    actualizados = 0
    
    for tf in timeframes:
        tf_normalizado = normalizar_timeframe(tf)
        
        if tf != tf_normalizado:
            print(f"🔄 Normalizando: {tf} → {tf_normalizado}")
            c.execute('UPDATE trades SET timeframe = ? WHERE timeframe = ?', 
                     (tf_normalizado, tf))
            actualizados += c.rowcount
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ Actualización completa: {actualizados} registros normalizados")

if __name__ == '__main__':
    print("🚀 Normalizando timeframes en la base de datos...\n")
    actualizar_bd()