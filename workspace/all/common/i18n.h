#ifndef I18N_H
#define I18N_H

#include <string.h>
/* à inclure après SDL_ttf (voir sdl.h) */

/* Réglage défini dans config.c. Référence « weak » : un programme qui ne lie pas
 * config.c reste en anglais au lieu d'échouer à l'édition des liens. */
#ifdef __cplusplus
extern "C" {
#endif
extern int CFG_getLanguage(void) __attribute__((weak));
#ifdef __cplusplus
}
#endif

/* Traduction à l'affichage : les clés anglaises restent intactes dans le code
 * et dans les fichiers de configuration. Texte inconnu = renvoyé tel quel. */
static inline const char *tr(const char *s)
{
	static const char *const table[][2] = {
#include "i18n_fr.h"
	};
	if (!s || !s[0] || !CFG_getLanguage || CFG_getLanguage() != 1)
		return s;
	for (size_t i = 0; i < sizeof(table) / sizeof(table[0]); i++)
		if (table[i][0][0] == s[0] && strcmp(table[i][0], s) == 0)
			return table[i][1];
	return s;
}

/* __VA_ARGS__ : la couleur peut être un littéral contenant des virgules */
#define TTF_RenderUTF8_Blended(font, text, ...) TTF_RenderUTF8_Blended(font, tr(text), __VA_ARGS__)
#define TTF_SizeUTF8(font, text, ...) TTF_SizeUTF8(font, tr(text), __VA_ARGS__)

#endif
