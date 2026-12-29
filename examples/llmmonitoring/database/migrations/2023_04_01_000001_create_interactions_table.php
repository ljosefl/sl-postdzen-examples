<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

class CreateInteractionsTable extends Migration
{
    public function up()
    {
        Schema::create('interactions', function (Blueprint $table) {
            $table->id();
            $table->unsignedBigInteger('agent_id');
            $table->text('message');
            $table->timestamps();

            $table->foreign('agent_id')->references('id')->on('agents');
        });
    }

    public function down()
    {
        Schema::dropIfExists('interactions');
    }
}