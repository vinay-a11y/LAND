import { NextResponse } from 'next/server';

const FASTAPI_BASE_URL = 'http://localhost:8000/api';

export async function GET(request, { params }) {
  const path = params.path ? params.path.join('/') : '';
  const url = `${FASTAPI_BASE_URL}/${path}`;
  
  try {
    const response = await fetch(url, {
      method: 'GET',
      headers: {
        'Authorization': request.headers.get('authorization') || '',
        'Content-Type': 'application/json',
      },
    });
    
    const data = await response.json();
    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to fetch from backend', details: error.message },
      { status: 500 }
    );
  }
}

export async function POST(request, { params }) {
  const path = params.path ? params.path.join('/') : '';
  const url = `${FASTAPI_BASE_URL}/${path}`;
  
  try {
    const body = await request.json();
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Authorization': request.headers.get('authorization') || '',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
    });
    
    const data = await response.json();
    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to post to backend', details: error.message },
      { status: 500 }
    );
  }
}

export async function PUT(request, { params }) {
  const path = params.path ? params.path.join('/') : '';
  const url = `${FASTAPI_BASE_URL}/${path}`;
  
  try {
    const body = await request.json();
    const response = await fetch(url, {
      method: 'PUT',
      headers: {
        'Authorization': request.headers.get('authorization') || '',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
    });
    
    const data = await response.json();
    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to update backend', details: error.message },
      { status: 500 }
    );
  }
}

export async function DELETE(request, { params }) {
  const path = params.path ? params.path.join('/') : '';
  const url = `${FASTAPI_BASE_URL}/${path}`;
  
  try {
    const response = await fetch(url, {
      method: 'DELETE',
      headers: {
        'Authorization': request.headers.get('authorization') || '',
        'Content-Type': 'application/json',
      },
    });
    
    if (response.status === 204) {
      return new NextResponse(null, { status: 204 });
    }
    
    const data = await response.json();
    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    return NextResponse.json(
      { error: 'Failed to delete from backend', details: error.message },
      { status: 500 }
    );
  }
}
