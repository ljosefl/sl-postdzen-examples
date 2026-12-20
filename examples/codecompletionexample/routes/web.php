<?php

use Illuminate\Support\Facades\Route;

require __DIR__.'/../app/Http/routes.php';

Route::get('/', function () {
    return view('welcome');
});