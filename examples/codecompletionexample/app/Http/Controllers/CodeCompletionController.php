<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\CodeCompletionService;

class CodeCompletionController extends Controller
{
    public function getSuggestions(Request $request) {
        $codeCompletion = new CodeCompletionService();
        $suggestions = $codeCompletion->suggestCompletion($request->input('prefix'), $request->input('limit', 10));
        return response()->json($suggestions);
    }
}