# Movie Ticket Booking System

CSCN73010 - Software Quality III: Build and Release

Assignment 4 - Fall 2026

## Overview

A Python movie ticket booking system demonstrating software
packaging and automated acceptance testing.

## Business Rules

- Customers must be at least 13 years old.
- Ticket quantities must be greater than zero.
- Customers cannot book more tickets than available seats.
- Successful bookings reduce the available seat count.
- Sold-out movies cannot accept additional bookings.

## Development Setup

    python -m venv .venv
    python -m pip install build pytest
    python -m pip install -e .

## Build Distributions

    python -m build

## Run the Application

    python -m movie_booking

Alternatively, after installation:

    movie-booking

## Run Tests

    python -m pytest -v