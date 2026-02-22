
import { NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

export async function GET(request) {
    const { searchParams } = new URL(request.url);
    const fileName = searchParams.get('file');

    if (!fileName) {
        return new NextResponse('Missing file parameter', { status: 400 });
    }

    // Seguridad: Prevenir directory traversal
    const safeFileName = path.basename(fileName);
    // Los archivos están en la raíz del proyecto (c:/Users/edu/UNSA/)
    const filePath = path.join('C:/Users/edu/UNSA', safeFileName);

    console.log(`Intentando abrir doc: ${filePath}`);

    if (!fs.existsSync(filePath)) {
        console.error(`Archivo no encontrado en disco: ${filePath}`);
        return new NextResponse('File not found', { status: 404 });
    }

    const fileBuffer = fs.readFileSync(filePath);

    return new NextResponse(fileBuffer, {
        headers: {
            'Content-Type': 'application/pdf',
            'Content-Disposition': `inline; filename="${safeFileName}"`,
        },
    });
}
