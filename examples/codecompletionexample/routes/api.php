<?php

use Illuminate\Support\Facades\Route;

Route::get('/code-completion', 'CodeCompletionController@getSuggestions');