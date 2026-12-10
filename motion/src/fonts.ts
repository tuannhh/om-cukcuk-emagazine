import { loadFont } from '@remotion/fonts';
import { staticFile } from 'remotion';

let started = false;
export const ensureFonts = () => {
  if (started) return;
  started = true;
  loadFont({ family: 'Barlow Condensed', url: staticFile('fonts/BarlowCondensedCaps-Light.ttf'), weight: '300' });
  loadFont({ family: 'Barlow Condensed', url: staticFile('fonts/BarlowCondensedCaps-SemiBold.ttf'), weight: '600' });
  loadFont({ family: 'Barlow Condensed', url: staticFile('fonts/BarlowCondensedCaps-Bold.ttf'), weight: '700' });
  loadFont({ family: 'Barlow Condensed', url: staticFile('fonts/BarlowCondensedCaps-ExtraBold.ttf'), weight: '800' });
  loadFont({ family: 'Be Vietnam Pro', url: staticFile('fonts/BeVietnamPro-Medium.ttf'), weight: '500' });
  loadFont({ family: 'Be Vietnam Pro', url: staticFile('fonts/BeVietnamPro-Bold.ttf'), weight: '700' });
  loadFont({ family: 'Be Vietnam Pro', url: staticFile('fonts/BeVietnamPro-ExtraBold.ttf'), weight: '800' });
  loadFont({ family: 'Playfair Italic', url: staticFile('fonts/PlayfairItalic.ttf'), weight: '400 900', style: 'italic' });
};
