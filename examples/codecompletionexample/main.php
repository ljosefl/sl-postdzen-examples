<?php

// Пример использования системы автоматического завершения кода для PHP с использованием Laravel.

use Illuminate\Support\Facades\Route;

require __DIR__ . '/vendor/autoload.php';

// Создание маршрута для примера завершения кода
Route::get('/code-completion', function () {
    // Пример запроса к системе завершения кода
    $codeCompletion = new CodeCompletionService();
    $suggestions = $codeCompletion->suggestCompletion("Route::get('/example", 10);
    
    return json_encode($suggestions);
});

// Запуск Laravel
$app = require_once __DIR__.'/bootstrap/app.php';
$kernel = $app->make(Illuminate\Contracts\Http\Kernel::class);
$response = $kernel->handle(
    $request = Illuminate\Http\Request::capture()
);
$response->send();
$kernel->terminate($request, $response);