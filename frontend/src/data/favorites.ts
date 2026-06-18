export interface Favorite {
  id: number;
  productId: number;
  title: string;
  price: number;
  image: string;
  addedAt: number;
}

let favorites: Favorite[] = [
  { id: 1, productId: 1, title: 'nova 16 Ultra', price: 4199, image: '/goods/428_428_00ADDBB12522603D4B061E09B32ED29B.png', addedAt: Date.now() - 86400000 },
  { id: 2, productId: 3, title: 'Mate 60 Pro', price: 5499, image: '/goods/428_428_4F0A5425DF2168590152D5FCBB16BBBC.png', addedAt: Date.now() - 172800000 },
  { id: 3, productId: 5, title: 'WATCH GT 4', price: 1499, image: '/goods/428_428_162FFD53E0BD9BD021125F5296A50DC2.png', addedAt: Date.now() - 259200000 },
  { id: 4, productId: 8, title: 'MatePad 11', price: 2599, image: '/goods/428_428_64C58FB8D8288D251CB84FEF30871DF0.png', addedAt: Date.now() - 345600000 },
  { id: 5, productId: 10, title: 'MateBook X Pro', price: 8999, image: '/goods/428_428_AA57970C1D3F3CA269822ED70A7132A7.png', addedAt: Date.now() - 432000000 },
];

export const getFavorites = (): Favorite[] => favorites;

export const addFavorite = (productId: number, title: string, price: number, image: string): boolean => {
  const exists = favorites.find(f => f.productId === productId);
  if (exists) return false;
  favorites.push({
    id: Date.now(),
    productId,
    title,
    price,
    image,
    addedAt: Date.now(),
  });
  return true;
};

export const removeFavorite = (productId: number): boolean => {
  const index = favorites.findIndex(f => f.productId === productId);
  if (index === -1) return false;
  favorites.splice(index, 1);
  return true;
};

export const isFavorite = (productId: number): boolean => {
  return favorites.some(f => f.productId === productId);
};