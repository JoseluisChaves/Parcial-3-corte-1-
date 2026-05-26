Algoritmo GestorGrupoMundial

	Definir equipos Como Cadena
	Definir local, visitante Como Cadena
	Definir golesLocal, golesVisitante Como Entero
	Definir opcion, i Como Entero
	Definir indLocal, indVisitante Como Entero
	Definir continuar Como Logico

	Dimension equipos[4]
	Dimension PJ[4], PG[4], PE[4], PP[4]
	Dimension GF[4], GC[4], DG[4], PTS[4]

	equipos[1] <- "Colombia"
	equipos[2] <- "Brasil"
	equipos[3] <- "Argentina"
	equipos[4] <- "Uruguay"

	Para i <- 1 Hasta 4 Hacer
		PJ[i] <- 0
		PG[i] <- 0
		PE[i] <- 0
		PP[i] <- 0
		GF[i] <- 0
		GC[i] <- 0
		DG[i] <- 0
		PTS[i] <- 0
	FinPara

	Escribir "========================================"
	Escribir "  GESTOR DE GRUPO - MUNDIAL DE FÚTBOL  "
	Escribir "========================================"

	continuar <- Verdadero

	Mientras continuar Hacer

		Escribir ""
		Escribir "--- MENU PRINCIPAL ---"
		Escribir "1. Registrar partido"
		Escribir "2. Ver tabla de posiciones"
		Escribir "3. Salir"
		Leer opcion

		Si opcion = 1 Entonces

			Escribir "Equipos: 1-Colombia  2-Brasil  3-Argentina  4-Uruguay"
			Escribir "Numero del equipo LOCAL:"
			Leer indLocal
			Escribir "Numero del equipo VISITANTE:"
			Leer indVisitante

			Escribir "Goles de ", equipos[indLocal], ":"
			Leer golesLocal
			Escribir "Goles de ", equipos[indVisitante], ":"
			Leer golesVisitante

			PJ[indLocal] <- PJ[indLocal] + 1
			PJ[indVisitante] <- PJ[indVisitante] + 1
			GF[indLocal] <- GF[indLocal] + golesLocal
			GC[indLocal] <- GC[indLocal] + golesVisitante
			GF[indVisitante] <- GF[indVisitante] + golesVisitante
			GC[indVisitante] <- GC[indVisitante] + golesLocal
			DG[indLocal] <- GF[indLocal] - GC[indLocal]
			DG[indVisitante] <- GF[indVisitante] - GC[indVisitante]

			Si golesLocal > golesVisitante Entonces
				PG[indLocal] <- PG[indLocal] + 1
				PP[indVisitante] <- PP[indVisitante] + 1
				PTS[indLocal] <- PTS[indLocal] + 3
				Escribir "Gana ", equipos[indLocal]
			SiNo
				Si golesLocal < golesVisitante Entonces
					PG[indVisitante] <- PG[indVisitante] + 1
					PP[indLocal] <- PP[indLocal] + 1
					PTS[indVisitante] <- PTS[indVisitante] + 3
					Escribir "Gana ", equipos[indVisitante]
				SiNo
					PE[indLocal] <- PE[indLocal] + 1
					PE[indVisitante] <- PE[indVisitante] + 1
					PTS[indLocal] <- PTS[indLocal] + 1
					PTS[indVisitante] <- PTS[indVisitante] + 1
					Escribir "Empate"
				FinSi
			FinSi

			Escribir "Partido registrado."

		SiNo
			Si opcion = 2 Entonces

				Escribir "================================================"
				Escribir "       TABLA DE POSICIONES - GRUPO A"
				Escribir "================================================"
				Escribir "Equipo        PJ  PG  PE  PP  GF  GC  DG  PTS"
				Escribir "------------------------------------------------"
				Para i <- 1 Hasta 4 Hacer
					Escribir equipos[i], "  ", PJ[i], "  ", PG[i], "  ", PE[i], "  ", PP[i], "  ", GF[i], "  ", GC[i], "  ", DG[i], "  ", PTS[i]
				FinPara
				Escribir "================================================"

			SiNo
				Si opcion = 3 Entonces
					Escribir "Hasta luego!"
					continuar <- Falso
				SiNo
					Escribir "Opcion no valida."
				FinSi
			FinSi
		FinSi

	FinMientras

FinAlgoritmo
