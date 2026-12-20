<?php

class CodeCompletionService {
    public function suggestCompletion($prefix, $limit) {
        // Пример функции для получения предложений завершения кода
        $suggestions = [
            "Route::get('/example', [ExampleController::class, 'index'])",
            "Route::get('/example', function () { return 'Hello World'; })",
            "Route::get('/example', 'ExampleController@index')"
        ];
        
        // Фильтрация предложений по префиксу
        $filteredSuggestions = array_filter($suggestions, function($suggestion) use ($prefix) {
            return strpos($suggestion, $prefix) === 0;
        });
        
        // Возвращение первых $limit предложений
        return array_slice($filteredSuggestions, 0, $limit);
    }
}