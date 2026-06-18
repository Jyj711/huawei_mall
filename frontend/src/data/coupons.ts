export interface Coupon {
  id: number;
  name: string;
  discount: number;
  minAmount: number;
  validUntil: string;
  used: boolean;
}

export const coupons: Coupon[] = [
  { id: 1, name: '新人专享券', discount: 100, minAmount: 1000, validUntil: '2026-12-31', used: false },
  { id: 2, name: '会员折扣券', discount: 200, minAmount: 2000, validUntil: '2026-09-30', used: false },
  { id: 3, name: '限时特惠券', discount: 50, minAmount: 500, validUntil: '2026-06-30', used: false },
  { id: 4, name: '手机专享券', discount: 300, minAmount: 3000, validUntil: '2026-08-15', used: true },
  { id: 5, name: '穿戴配件券', discount: 100, minAmount: 800, validUntil: '2026-07-20', used: true },
];

export const getAvailableCoupons = (): Coupon[] => coupons.filter(c => !c.used);

export const getAllCoupons = (): Coupon[] => coupons;